"""PiattoAI REST API v1 routes."""
from __future__ import annotations

import io
import json
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field

from app.core.food_knowledge import COOKING_METHODS, DISHES_DB, INGREDIENTS_DB, PACKAGED_DB, search_ontology
from app.db.database import (
    add_correction,
    add_inventory_item,
    add_meal_log,
    delete_inventory_item,
    delete_meal_log,
    list_corrections,
    list_inventory,
    list_meal_logs,
    save_digital_twin,
    update_before_after,
)
from app.services.gemini_provider import PROMPT_TEMPLATES, enrich_analysis_with_gemini, get_provider_status
from app.services.nutrition_engine import compute_nutrition
from app.services.packaged_service import lookup_barcode, parse_nutrition_label_text
from app.services.spatial_engine import build_spatial_digital_twin
from app.services.vision_pipeline import (
    MODEL_REGISTRY,
    assess_image_quality,
    compute_dhash,
    extract_visual_features,
    hamming_distance_hex,
    segment_image_regions,
)

ROOT = Path(__file__).resolve().parents[3]
ALLOWED_MIME = {"image/jpeg", "image/png", "image/webp", "image/jpg"}
MAX_IMAGE_BYTES = 12 * 1024 * 1024

router = APIRouter(prefix="/api/v1")


class ComponentOverride(BaseModel):
    ingredient_id: str
    label: Optional[str] = None
    mass_g: float = Field(..., ge=0.0, le=5000.0)
    mass_std_g: Optional[float] = None
    visibility: str = "user_confirmed"
    provenance: str = "user_confirmed"
    shape_3d: Optional[str] = None
    pos_3d: Optional[List[float]] = None
    radius_cm: Optional[float] = None
    height_cm: Optional[float] = None
    bbox_norm: Optional[List[float]] = None
    layer_order: Optional[int] = None


class SimulationRequest(BaseModel):
    dish_id: str
    components: List[ComponentOverride]
    cooking_method: str = "boiling_simmering"
    serving_scale: float = Field(1.0, ge=0.1, le=5.0)
    plate_diameter_cm: Optional[float] = Field(None, ge=8.0, le=50.0)
    kitchen_scale_g: Optional[float] = Field(None, ge=5.0, le=5000.0)
    view_angles: List[str] = Field(default_factory=lambda: ["top_down"])


class CompareRequest(BaseModel):
    left_dish_id: str
    right_dish_id: str
    normalize_per_100g: bool = False


class MealLogCreate(BaseModel):
    twin_id: Optional[str] = None
    dish_name: str
    meal_category: str = "lunch"
    consumption_status: str = "consumed"
    consumed_fraction: float = Field(1.0, ge=0.0, le=1.0)
    initial_mass_g: float = Field(..., gt=0.0)
    remaining_mass_g: float = Field(0.0, ge=0.0)
    waste_reason: str = ""
    energy_kcal: float = Field(..., ge=0.0)
    protein_g: float = Field(..., ge=0.0)
    carbs_g: float = Field(..., ge=0.0)
    fat_g: float = Field(..., ge=0.0)
    fiber_g: float = 0.0
    sodium_mg: float = 0.0
    notes: str = ""


class BeforeAfterUpdate(BaseModel):
    remaining_mass_g: float = Field(..., ge=0.0)
    waste_reason: str = ""


class InventoryCreate(BaseModel):
    item_name: str
    category: str = "Pantry"
    quantity_g: float = Field(250.0, gt=0.0)
    unit: str = "g"
    purchase_date: Optional[str] = None
    expiry_date: Optional[str] = ""
    estimated_cost_inr: float = Field(0.0, ge=0.0)
    storage_guidance: str = ""


class LabelParseRequest(BaseModel):
    raw_text: str = Field(..., min_length=3, max_length=4000)
    serving_size_g: float = Field(100.0, gt=0.0, le=2000.0)


class CorrectionCreate(BaseModel):
    twin_id: Optional[str] = None
    correction_type: str
    original_value: str
    corrected_value: str


@router.get("/health")
def health_check() -> Dict[str, Any]:
    return {
        "status": "ok",
        "service": "PiattoAI",
        "version": "2.0.0",
        "models_loaded": {
            "piatto_vision": MODEL_REGISTRY.vision is not None,
            "piatto_mass_hybrid": MODEL_REGISTRY.mass_hybrid is not None,
            "piatto_gravy_mix": MODEL_REGISTRY.gravy_mix is not None,
            "piatto_recipe": MODEL_REGISTRY.recipe is not None,
        },
        "provider": get_provider_status(),
    }


@router.post("/analyze")
async def analyze_meal(
    files: List[UploadFile] = File(default=[]),
    dish_hint: Optional[str] = Form(default=None),
    view_angles: str = Form(default="top_down"),
    plate_diameter_cm: Optional[float] = Form(default=None),
    kitchen_scale_g: Optional[float] = Form(default=None),
    cooking_method: Optional[str] = Form(default=None),
    user_notes: str = Form(default=""),
    use_gemini_enrichment: bool = Form(default=False),
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    parsed_angles = [a.strip() for a in view_angles.split(",") if a.strip()] or ["top_down"]
    image_reports = []
    seen_hashes: List[str] = []
    duplicate_warnings: List[str] = []
    primary_features = None
    primary_segments = []
    first_image_bytes: Optional[bytes] = None

    for idx, f in enumerate(files):
        if f.content_type and f.content_type.lower() not in ALLOWED_MIME:
            raise HTTPException(status_code=400, detail=f"Unsupported media type: {f.content_type}")
        raw = await f.read()
        if len(raw) > MAX_IMAGE_BYTES:
            raise HTTPException(status_code=413, detail="Image exceeds 12 MB safety limit.")
        try:
            img = Image.open(io.BytesIO(raw))
            img.verify()
            img = Image.open(io.BytesIO(raw)).convert("RGB")
        except (UnidentifiedImageError, Exception):
            raise HTTPException(status_code=400, detail=f"Corrupted or invalid image upload: {f.filename}")

        if idx == 0:
            first_image_bytes = raw
        q = assess_image_quality(img)
        dhash = compute_dhash(img)
        is_dup = any(hamming_distance_hex(dhash, h) <= 4 for h in seen_hashes)
        if is_dup:
            duplicate_warnings.append(f"Image '{f.filename}' appears near-identical to an earlier view (excluded from double-counting).")
        else:
            seen_hashes.append(dhash)

        feats = extract_visual_features(img)
        if primary_features is None:
            primary_features = feats
            primary_segments = segment_image_regions(img)
        else:
            primary_features = 0.5 * (primary_features + feats)

        image_reports.append({
            "filename": f.filename or f"view_{idx + 1}.jpg",
            "angle": parsed_angles[idx] if idx < len(parsed_angles) else "oblique_45",
            "dhash": dhash,
            "is_duplicate": is_dup,
            "quality": q,
        })

    if primary_features is None:
        if not dish_hint or dish_hint not in DISHES_DB:
            dish_hint = "south_indian_thali"
        vision_res = MODEL_REGISTRY.predict_dish_from_features(
            features=np.zeros(32, dtype=np.float32),
            hint_dish_id=dish_hint,
        )
    else:
        vision_res = MODEL_REGISTRY.predict_dish_from_features(
            features=primary_features,
            hint_dish_id=dish_hint if (dish_hint and dish_hint in DISHES_DB) else None,
        )

    dish_id = vision_res["primary_dish_id"]
    dish = DISHES_DB[dish_id]
    eff_cooking = cooking_method if cooking_method in COOKING_METHODS else dish["cooking_method"]
    unique_view_count = max(1, len(seen_hashes)) if files else len(set(parsed_angles))

    spatial = build_spatial_digital_twin(
        dish=dish,
        components=dish["components"],
        view_angles=parsed_angles,
        plate_diameter_cm=plate_diameter_cm,
        kitchen_scale_g=kitchen_scale_g,
    )

    mean_dens = sum(n["density_g_cm3"]["mean"] for n in spatial["nodes"]) / max(1, len(spatial["nodes"]))
    mass_ml = MODEL_REGISTRY.predict_hybrid_mass(
        geo_volume_cm3=spatial["total_estimated_volume_cm3"],
        mean_density=mean_dens,
        plate_diameter_cm=spatial["plate_diameter_cm"],
        num_views=unique_view_count,
        is_gravy_rich=bool(dish.get("is_gravy_rich", False)),
    )

    nutrition = compute_nutrition(
        components=dish["components"],
        cooking_method=eff_cooking,
        serving_scale=1.0,
        target_total_mass_g=kitchen_scale_g,
    )

    gemini_res = (
        await enrich_analysis_with_gemini(dish["name"], dish["cuisine"], first_image_bytes, user_notes)
        if use_gemini_enrichment
        else {"used": False, "provider": "local_self_contained"}
    )

    evidence_graph = {
        "input_mode": "multi_view_photo" if unique_view_count >= 2 else ("single_photo" if files else "reference_dish_exploration"),
        "duplicate_views_filtered": len(duplicate_warnings),
        "duplicate_warnings": duplicate_warnings,
        "measurement_hierarchy": spatial["measurement_method"],
        "models_invoked": [vision_res["model_version"], mass_ml["model_version"], "deterministic-nutrition-v2"],
        "epistemic_breakdown": {
            "directly_observed": [c["label"] for c in dish["components"] if c["visibility"] == "directly_observed"],
            "partially_occluded": [c["label"] for c in dish["components"] if c["visibility"] == "partially_occluded"],
            "inferred_hidden_or_emulsified": [
                c["label"] for c in dish["components"] if c["visibility"] in ("hidden_dissolved", "liquid_emulsion", "surface_cue_inferred")
            ],
        },
    }

    payload = {
        "dish": {
            "id": dish["id"],
            "name": dish["name"],
            "alt_names": dish["alt_names"],
            "local_names": dish["local_names"],
            "cuisine": dish["cuisine"],
            "region": dish["region"],
            "dish_family": dish["dish_family"],
            "similar_dishes": dish["similar_dishes"],
            "clarifying_questions": dish["clarifying_questions"],
            "recipe_candidates": dish["recipe_candidates"],
        },
        "vision": vision_res,
        "image_quality_reports": image_reports,
        "pixel_segments_2d": primary_segments,
        "spatial_3d": spatial,
        "mass_estimation": {
            "deterministic_total_g": nutrition["mass_balance"]["total_cooked_mass_g"],
            "ml_hybrid_estimate_g": mass_ml["predicted_mass_g"],
            "conformal_90_interval_g": [mass_ml["conformal_low_90_g"], mass_ml["conformal_high_90_g"]],
            "kitchen_scale_override_g": kitchen_scale_g,
        },
        "nutrition": nutrition,
        "evidence_graph": evidence_graph,
        "gemini_enrichment": gemini_res,
        "total_latency_ms": round((time.perf_counter() - t0) * 1000.0, 2),
    }

    saved = save_digital_twin(dish["id"], dish["name"], payload)
    payload["digital_twin_meta"] = saved
    return payload


@router.post("/simulate")
def simulate_digital_twin(req: SimulationRequest) -> Dict[str, Any]:
    dish = DISHES_DB.get(req.dish_id)
    if not dish:
        raise HTTPException(status_code=404, detail=f"Unknown dish_id: {req.dish_id}")

    merged_comps = []
    for idx, c in enumerate(req.components):
        orig = dish["components"][idx] if idx < len(dish["components"]) else {}
        ing = INGREDIENTS_DB.get(c.ingredient_id)
        if not ing:
            raise HTTPException(status_code=400, detail=f"Unknown ingredient_id: {c.ingredient_id}")
        merged_comps.append({
            "ingredient_id": c.ingredient_id,
            "label": c.label or ing["name"],
            "mass_g": c.mass_g,
            "mass_std_g": c.mass_std_g if c.mass_std_g is not None else round(c.mass_g * 0.08, 2),
            "visibility": c.visibility,
            "provenance": c.provenance,
            "shape_3d": c.shape_3d or orig.get("shape_3d", "mound"),
            "pos_3d": c.pos_3d or orig.get("pos_3d", [0.0, idx * 0.4, 0.0]),
            "radius_cm": (c.radius_cm or orig.get("radius_cm", 4.5)) * (req.serving_scale ** 0.33),
            "height_cm": (c.height_cm or orig.get("height_cm", 2.0)) * (req.serving_scale ** 0.33),
            "bbox_norm": c.bbox_norm or orig.get("bbox_norm", [0.2, 0.2, 0.8, 0.8]),
            "layer_order": c.layer_order if c.layer_order is not None else idx,
        })

    nutrition = compute_nutrition(
        components=merged_comps,
        cooking_method=req.cooking_method,
        serving_scale=req.serving_scale,
        target_total_mass_g=req.kitchen_scale_g,
    )
    spatial = build_spatial_digital_twin(
        dish=dish,
        components=merged_comps,
        view_angles=req.view_angles,
        plate_diameter_cm=req.plate_diameter_cm,
        kitchen_scale_g=req.kitchen_scale_g,
    )

    return {
        "is_simulation": True,
        "simulation_notice": "Hypothetical composition simulation — real meal diary records remain unchanged.",
        "nutrition": nutrition,
        "spatial_3d": spatial,
    }


@router.post("/compare")
def compare_dishes(req: CompareRequest) -> Dict[str, Any]:
    left = DISHES_DB.get(req.left_dish_id)
    right = DISHES_DB.get(req.right_dish_id)
    if not left or not right:
        raise HTTPException(status_code=404, detail="One or both dish IDs were not found.")

    n_left = compute_nutrition(left["components"], cooking_method=left["cooking_method"])
    n_right = compute_nutrition(right["components"], cooking_method=right["cooking_method"])

    m_l = max(1.0, n_left["mass_balance"]["total_cooked_mass_g"])
    m_r = max(1.0, n_right["mass_balance"]["total_cooked_mass_g"])
    scale_l = (100.0 / m_l) if req.normalize_per_100g else 1.0
    scale_r = (100.0 / m_r) if req.normalize_per_100g else 1.0

    metrics = ["energy_kcal", "protein_g", "carbs_g", "fat_g", "saturated_fat_g", "fiber_g", "sodium_mg", "iron_mg", "calcium_mg"]
    deltas = []
    for k in metrics:
        vl = round((n_left["nutrients"][k]["value"] or 0.0) * scale_l, 1)
        vr = round((n_right["nutrients"][k]["value"] or 0.0) * scale_r, 1)
        deltas.append({"nutrient": k, "left": vl, "right": vr, "delta_right_minus_left": round(vr - vl, 1)})

    left_ings = {c["ingredient_id"] for c in left["components"]}
    right_ings = {c["ingredient_id"] for c in right["components"]}

    return {
        "normalized_basis": "per_100g_cooked" if req.normalize_per_100g else "per_typical_serving",
        "left": {"id": left["id"], "name": left["name"], "cuisine": left["cuisine"], "mass_g": m_l, "nutrition": n_left},
        "right": {"id": right["id"], "name": right["name"], "cuisine": right["cuisine"], "mass_g": m_r, "nutrition": n_right},
        "nutrient_deltas": deltas,
        "shared_ingredients": sorted(left_ings & right_ings),
        "unique_to_left": sorted(left_ings - right_ings),
        "unique_to_right": sorted(right_ings - left_ings),
    }


@router.get("/packaged/catalog")
def list_packaged_catalog() -> Dict[str, Any]:
    return {"items": list(PACKAGED_DB.values())}


@router.get("/packaged/barcode/{barcode}")
async def get_packaged_by_barcode(barcode: str) -> Dict[str, Any]:
    return await lookup_barcode(barcode)


@router.post("/packaged/parse-label")
def parse_label(req: LabelParseRequest) -> Dict[str, Any]:
    return parse_nutrition_label_text(req.raw_text, serving_size_g=req.serving_size_g)


@router.get("/encyclopedia")
def get_encyclopedia(q: str = "") -> Dict[str, Any]:
    res = search_ontology(q)
    res["cooking_methods"] = COOKING_METHODS
    return res


@router.get("/dishes")
def list_dishes() -> Dict[str, Any]:
    return {"dishes": list(DISHES_DB.values()), "ingredients": INGREDIENTS_DB, "cooking_methods": COOKING_METHODS}


@router.get("/diary")
def get_diary() -> Dict[str, Any]:
    logs = list_meal_logs(limit=100)
    consumed_logs = [l for l in logs if l["consumption_status"] == "consumed"]
    totals = {
        "energy_kcal": round(sum(l["energy_kcal"] * l["consumed_fraction"] for l in consumed_logs), 1),
        "protein_g": round(sum(l["protein_g"] * l["consumed_fraction"] for l in consumed_logs), 1),
        "carbs_g": round(sum(l["carbs_g"] * l["consumed_fraction"] for l in consumed_logs), 1),
        "fat_g": round(sum(l["fat_g"] * l["consumed_fraction"] for l in consumed_logs), 1),
        "fiber_g": round(sum((l.get("fiber_g") or 0.0) * l["consumed_fraction"] for l in consumed_logs), 1),
        "total_waste_g": round(sum(l["remaining_mass_g"] for l in logs), 1),
        "meals_logged": len(logs),
    }
    return {"logs": logs, "summary": totals}


@router.post("/diary")
def create_diary_entry(entry: MealLogCreate) -> Dict[str, Any]:
    return add_meal_log(entry.model_dump())


@router.patch("/diary/{log_id}/before-after")
def record_before_after(log_id: str, upd: BeforeAfterUpdate) -> Dict[str, Any]:
    res = update_before_after(log_id, upd.remaining_mass_g, upd.waste_reason)
    if not res:
        raise HTTPException(status_code=404, detail="Meal log not found.")
    return res


@router.delete("/diary/{log_id}")
def remove_diary_entry(log_id: str) -> Dict[str, Any]:
    if not delete_meal_log(log_id):
        raise HTTPException(status_code=404, detail="Meal log not found.")
    return {"deleted": True, "id": log_id}


@router.get("/inventory")
def get_inventory() -> Dict[str, Any]:
    items = list_inventory()
    total_cost = round(sum(float(i.get("estimated_cost_inr") or 0.0) for i in items), 1)
    inv_text = " ".join(i["item_name"].lower() for i in items)
    suggestions = []
    for d in DISHES_DB.values():
        matched = [
            c["label"]
            for c in d["components"]
            if any(tok in inv_text for tok in c["ingredient_id"].split("_") if len(tok) > 3)
        ]
        if matched:
            suggestions.append({
                "dish_id": d["id"],
                "name": d["name"],
                "cuisine": d["cuisine"],
                "matched_components": matched,
                "coverage_pct": round(len(matched) / max(1, len(d["components"])) * 100.0),
            })
    suggestions.sort(key=lambda s: s["coverage_pct"], reverse=True)
    return {"items": items, "total_estimated_cost_inr": total_cost, "recipe_suggestions": suggestions[:5]}


@router.post("/inventory")
def create_inventory(item: InventoryCreate) -> Dict[str, Any]:
    return add_inventory_item(item.model_dump())


@router.delete("/inventory/{item_id}")
def remove_inventory(item_id: str) -> Dict[str, Any]:
    if not delete_inventory_item(item_id):
        raise HTTPException(status_code=404, detail="Inventory item not found.")
    return {"deleted": True, "id": item_id}


@router.post("/corrections")
def submit_correction(corr: CorrectionCreate) -> Dict[str, Any]:
    return add_correction(corr.twin_id, corr.correction_type, corr.original_value, corr.corrected_value)


@router.get("/research/benchmarks")
def get_research_benchmarks() -> Dict[str, Any]:
    bench_path = ROOT / "ml" / "evaluation" / "benchmark_report.json"
    reg_path = ROOT / "ml" / "datasets" / "registry.json"
    ledger_path = ROOT / "ml" / "experiments" / "ledger.json"
    return {
        "benchmark_report": json.loads(bench_path.read_text()) if bench_path.exists() else None,
        "dataset_registry": json.loads(reg_path.read_text()) if reg_path.exists() else None,
        "experiment_ledger": json.loads(ledger_path.read_text()) if ledger_path.exists() else None,
        "prompt_templates": PROMPT_TEMPLATES,
        "corrections_queue": list_corrections(),
    }
