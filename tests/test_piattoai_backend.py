"""
Comprehensive PiattoAI Backend, Nutrition Math, Spatial 3D Geometry, ML Inference,
Packaged Food, Diary, Before/After, Inventory, and Security Test Suite.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.main import app
from app.services.nutrition_engine import compute_nutrition, reconcile_mass_balance, validate_packaged_label
from app.services.spatial_engine import integrate_component_volume_cm3

client = TestClient(app)


def _make_sample_jpeg(color=(210, 110, 50), size=(320, 320)) -> bytes:
    img = Image.new("RGB", size, color=color)
    # Add high-frequency texture so blur detector scores it crisp
    px = img.load()
    for x in range(40, 280, 4):
        for y in range(40, 280, 4):
            px[x, y] = (min(255, color[0] + 35), max(0, color[1] - 25), min(255, color[2] + 20))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return buf.getvalue()


def test_health_and_trained_models_loaded():
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert data["service"] == "PiattoAI"
    assert data["models_loaded"]["piatto_vision"] is True
    assert data["models_loaded"]["piatto_mass_hybrid"] is True
    assert data["models_loaded"]["piatto_gravy_mix"] is True
    assert data["models_loaded"]["piatto_recipe"] is True


def test_mass_balance_and_deterministic_nutrition():
    comps = [
        {"ingredient_id": "basmati_rice_cooked", "mass_g": 200.0},
        {"ingredient_id": "paneer_cooked", "mass_g": 100.0},
    ]
    bal = reconcile_mass_balance(comps, target_total_mass_g=350.0)
    assert bal["mass_balance_valid"] is True
    assert bal["unresolved_mass_g"] == 50.0
    assert abs(bal["percentage_sum"] - 100.0) < 0.2

    nut = compute_nutrition(comps, cooking_method="boiling_simmering")
    assert nut["atwater_validation"]["consistent"] is True
    assert nut["nutrients"]["energy_kcal"]["value"] > 500
    assert nut["nutrients"]["energy_kcal"]["low_90"] < nut["nutrients"]["energy_kcal"]["value"]
    assert nut["nutrients"]["energy_kcal"]["high_90"] > nut["nutrients"]["energy_kcal"]["value"]
    assert "milk" in nut["declared_allergens"]


def test_spatial_volume_integration_positive():
    assert integrate_component_volume_cm3("mound", 7.0, 4.0) > 250.0
    assert integrate_component_volume_cm3("burger_bun_pair", 5.4, 4.2) > 150.0
    assert integrate_component_volume_cm3("bowl_liquid", 5.0, 3.5) > 200.0


def test_multiview_real_image_analysis_and_duplicate_detection():
    img_bytes = _make_sample_jpeg((200, 90, 45))
    files = [
        ("files", ("top.jpg", img_bytes, "image/jpeg")),
        ("files", ("dup.jpg", img_bytes, "image/jpeg")),
    ]
    r = client.post(
        "/api/v1/analyze",
        files=files,
        data={"view_angles": "top_down,oblique_45", "plate_diameter_cm": "28", "kitchen_scale_g": "380"},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["vision"]["model_version"].startswith("piatto-vision")
    assert body["evidence_graph"]["duplicate_views_filtered"] == 1
    assert body["spatial_3d"]["measurement_method"] == "kitchen_scale_measured"
    assert abs(body["nutrition"]["mass_balance"]["total_cooked_mass_g"] - 380.0) < 0.5


def test_upload_security_rejects_non_image():
    files = [("files", ("exploit.txt", b"not an image", "text/plain"))]
    r = client.post("/api/v1/analyze", files=files)
    assert r.status_code == 400


def test_digital_twin_simulation_and_comparison():
    sim = client.post(
        "/api/v1/simulate",
        json={
            "dish_id": "gourmet_smash_burger",
            "components": [
                {"ingredient_id": "brioche_burger_bun", "mass_g": 78.0},
                {"ingredient_id": "beef_smash_patty", "mass_g": 150.0},
                {"ingredient_id": "cheddar_cheese_slice", "mass_g": 28.0},
            ],
            "cooking_method": "grilling_tava",
            "serving_scale": 1.0,
        },
    )
    assert sim.status_code == 200
    assert sim.json()["is_simulation"] is True
    assert sim.json()["nutrition"]["nutrients"]["protein_g"]["value"] > 45.0

    cmp = client.post(
        "/api/v1/compare",
        json={"left_dish_id": "paneer_butter_masala", "right_dish_id": "south_indian_thali", "normalize_per_100g": True},
    )
    assert cmp.status_code == 200
    assert cmp.json()["normalized_basis"] == "per_100g_cooked"
    assert len(cmp.json()["nutrient_deltas"]) >= 5


def test_packaged_barcode_and_label_parser():
    r = client.get("/api/v1/packaged/barcode/8901058851427")
    assert r.status_code == 200
    assert r.json()["found"] is True
    assert "Maggi" in r.json()["product"]["product_name"]

    parsed = client.post(
        "/api/v1/packaged/parse-label",
        json={"raw_text": "Energy 420 kcal, Protein 9.5 g, Total Carbohydrate 62 g, Sugar 4.2 g, Total Fat 14.5 g, Saturated Fat 6.0 g, Salt 1.5 g", "serving_size_g": 50.0},
    )
    assert parsed.status_code == 200
    ext = parsed.json()["extracted_per_100g"]
    assert ext["energy_kcal"] == 420.0
    assert ext["sodium_mg"] == 600.0  # 1.5g salt -> 600mg sodium
    assert parsed.json()["validation"]["label_consistent"] is True


def test_diary_before_after_and_inventory_crud():
    log = client.post(
        "/api/v1/diary",
        json={
            "dish_name": "South Indian Traditional Thali",
            "meal_category": "lunch",
            "consumption_status": "consumed",
            "initial_mass_g": 600.0,
            "energy_kcal": 620.0,
            "protein_g": 18.0,
            "carbs_g": 95.0,
            "fat_g": 16.0,
        },
    )
    assert log.status_code == 200
    lid = log.json()["id"]

    upd = client.patch(f"/api/v1/diary/{lid}/before-after", json={"remaining_mass_g": 120.0, "waste_reason": "leftover rice"})
    assert upd.status_code == 200
    assert abs(upd.json()["consumed_fraction"] - 0.8) < 0.01

    dele = client.delete(f"/api/v1/diary/{lid}")
    assert dele.status_code == 200

    inv = client.get("/api/v1/inventory")
    assert inv.status_code == 200
    assert len(inv.json()["items"]) >= 4


def test_research_benchmarks_endpoint():
    r = client.get("/api/v1/research/benchmarks")
    assert r.status_code == 200
    data = r.json()
    assert data["benchmark_report"] is not None
    assert data["dataset_registry"] is not None
    assert data["experiment_ledger"] is not None
