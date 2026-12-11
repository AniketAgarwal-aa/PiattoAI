"""
Deterministic Nutrition & Food Science Calculation Engine for PiattoAI.

Principles:
1. Never uses an LLM as the primary calculator.
2. Strictly distinguishes missing values (None) from zero (0.0).
3. Enforces physical mass-balance constraints: m_i >= 0 and sum(m_i) + m_unresolved == m_total_cooked.
4. Propagates ingredient mass uncertainty (std) into 90% prediction intervals for all nutrients.
5. Applies USDA/IFCT cooking yield and nutrient retention factors.
6. Validates energy via Atwater factors (4*protein + 4*carbs + 9*fat) and flags label discrepancies.
7. Produces a full per-ingredient audit trail.
"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional

from app.core.food_knowledge import COOKING_METHODS, INGREDIENTS_DB

CANONICAL_NUTRIENTS = [
    "energy_kcal", "protein_g", "carbs_g", "available_carbs_g", "fiber_g",
    "sugar_g", "added_sugar_g", "fat_g", "saturated_fat_g", "monounsaturated_fat_g",
    "polyunsaturated_fat_g", "trans_fat_g", "cholesterol_mg", "sodium_mg",
    "potassium_mg", "calcium_mg", "magnesium_mg", "iron_mg", "zinc_mg",
    "vitamin_c_mg", "vitamin_a_ug", "vitamin_b12_ug",
]


def reconcile_mass_balance(
    components: List[Dict[str, Any]],
    target_total_mass_g: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Enforces non-negative masses and reconciles constituent cooked masses against total edible mass.
    Allows an explicit unresolved_mass_g rather than inventing ingredients.
    """
    cleaned = []
    for comp in components:
        m = max(0.0, float(comp.get("mass_g", 0.0)))
        std = max(0.0, float(comp.get("mass_std_g", m * 0.12)))
        cleaned.append({**comp, "mass_g": round(m, 2), "mass_std_g": round(std, 2)})

    component_sum = sum(c["mass_g"] for c in cleaned)
    if target_total_mass_g is None or target_total_mass_g <= 0:
        total_mass = component_sum
        unresolved_mass = 0.0
    else:
        target = max(0.0, float(target_total_mass_g))
        if component_sum <= target + 1e-6:
            total_mass = target
            unresolved_mass = max(0.0, round(target - component_sum, 2))
        else:
            # Proportionally scale components to honor measured total mass (e.g. kitchen scale)
            scale = target / component_sum if component_sum > 0 else 1.0
            for c in cleaned:
                c["mass_g"] = round(c["mass_g"] * scale, 2)
                c["mass_std_g"] = round(c["mass_std_g"] * scale, 2)
            total_mass = target
            unresolved_mass = max(0.0, round(target - sum(c["mass_g"] for c in cleaned), 2))

    denom = total_mass if total_mass > 0 else 1.0
    for c in cleaned:
        c["percentage"] = round((c["mass_g"] / denom) * 100.0, 2)

    unresolved_pct = round((unresolved_mass / denom) * 100.0, 2)
    pct_sum = round(sum(c["percentage"] for c in cleaned) + unresolved_pct, 2)

    return {
        "components": cleaned,
        "total_cooked_mass_g": round(total_mass, 2),
        "unresolved_mass_g": round(unresolved_mass, 2),
        "unresolved_percentage": unresolved_pct,
        "percentage_sum": pct_sum,
        "mass_balance_valid": abs((sum(c["mass_g"] for c in cleaned) + unresolved_mass) - total_mass) < 0.15,
    }


def compute_nutrition(
    components: List[Dict[str, Any]],
    cooking_method: str = "boiling_simmering",
    serving_scale: float = 1.0,
    target_total_mass_g: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Deterministic nutrient calculation with uncertainty propagation (90% CI via z=1.645),
    cooking retention factors, raw-equivalent estimation, allergen aggregation, and audit trail.
    """
    method = COOKING_METHODS.get(cooking_method, COOKING_METHODS["boiling_simmering"])
    retention_map = method.get("retention", {})

    scaled_input = [
        {
            **c,
            "mass_g": max(0.0, float(c.get("mass_g", 0.0)) * max(0.05, float(serving_scale))),
            "mass_std_g": max(0.0, float(c.get("mass_std_g", float(c.get("mass_g", 0.0)) * 0.12)) * max(0.05, float(serving_scale))),
        }
        for c in components
    ]
    balance = reconcile_mass_balance(scaled_input, target_total_mass_g=target_total_mass_g)
    reconciled = balance["components"]

    totals: Dict[str, Optional[float]] = {k: 0.0 for k in CANONICAL_NUTRIENTS}
    variances: Dict[str, float] = {k: 0.0 for k in CANONICAL_NUTRIENTS}
    documented_counts: Dict[str, int] = {k: 0 for k in CANONICAL_NUTRIENTS}
    allergens = set()
    audit_trail: List[Dict[str, Any]] = []
    total_raw_equiv_g = 0.0
    total_edible_g = 0.0

    for comp in reconciled:
        ing_id = comp["ingredient_id"]
        ing = INGREDIENTS_DB.get(ing_id)
        if not ing:
            continue

        cooked_mass_g = comp["mass_g"]
        mass_std_g = comp["mass_std_g"]
        edible_frac = float(ing.get("edible_fraction", 1.0))
        edible_g = cooked_mass_g * edible_frac
        edible_std_g = mass_std_g * edible_frac
        yield_factor = float(ing.get("raw_to_cooked_yield", 1.0))
        raw_equiv_g = cooked_mass_g / yield_factor if yield_factor > 0 else cooked_mass_g

        total_edible_g += edible_g
        total_raw_equiv_g += raw_equiv_g

        for al in ing.get("allergens", []):
            allergens.add(al)

        per_100 = ing["nutrients_per_100g"]
        contrib: Dict[str, Optional[float]] = {}

        for key in CANONICAL_NUTRIENTS:
            val_100 = per_100.get(key)
            if val_100 is None:
                contrib[key] = None
                continue
            ret = float(retention_map.get(key, 1.0))
            effective_per_g = (float(val_100) * ret) / 100.0
            amount = edible_g * effective_per_g
            # Propagate both mass uncertainty and ~5% food-composition database variance
            var_mass = (edible_std_g * effective_per_g) ** 2
            var_db = (amount * 0.05) ** 2
            totals[key] = (totals[key] or 0.0) + amount
            variances[key] += var_mass + var_db
            documented_counts[key] += 1
            contrib[key] = round(amount, 2)

        audit_trail.append({
            "ingredient_id": ing_id,
            "label": comp.get("label", ing["name"]),
            "cooked_mass_g": round(cooked_mass_g, 2),
            "edible_mass_g": round(edible_g, 2),
            "raw_equivalent_mass_g": round(raw_equiv_g, 2),
            "mass_std_g": round(mass_std_g, 2),
            "percentage": comp["percentage"],
            "visibility": comp.get("visibility", "visually_estimated"),
            "provenance": comp.get("provenance", "visually_estimated"),
            "source_reference": ing["source"],
            "density_g_cm3": ing["density_g_cm3"],
            "color_hex": ing["color_hex"],
            "energy_kcal": contrib.get("energy_kcal"),
            "protein_g": contrib.get("protein_g"),
            "carbs_g": contrib.get("carbs_g"),
            "fat_g": contrib.get("fat_g"),
            "fiber_g": contrib.get("fiber_g"),
            "sodium_mg": contrib.get("sodium_mg"),
        })

    # Format final nutrients with 90% prediction intervals (z = 1.645)
    summary: Dict[str, Any] = {}
    for key in CANONICAL_NUTRIENTS:
        if documented_counts[key] == 0:
            summary[key] = {"value": None, "low_90": None, "high_90": None, "std": None, "status": "missing"}
        else:
            val = totals[key] or 0.0
            std = math.sqrt(variances[key])
            low = max(0.0, val - 1.645 * std)
            high = val + 1.645 * std
            summary[key] = {
                "value": round(val, 1),
                "low_90": round(low, 1),
                "high_90": round(high, 1),
                "std": round(std, 1),
                "status": "computed",
            }

    # Atwater energy consistency check
    p_val = summary["protein_g"]["value"] or 0.0
    c_val = summary["carbs_g"]["value"] or 0.0
    f_val = summary["fat_g"]["value"] or 0.0
    atwater_kcal = round(4.0 * p_val + 4.0 * c_val + 9.0 * f_val, 1)
    reported_kcal = summary["energy_kcal"]["value"] or 0.0
    kcal_diff_pct = round(abs(reported_kcal - atwater_kcal) / max(1.0, reported_kcal) * 100.0, 2)

    return {
        "cooking_method": cooking_method,
        "cooking_method_label": method["label"],
        "cooking_notes": method["notes"],
        "serving_scale": round(serving_scale, 3),
        "mass_balance": {
            "total_cooked_mass_g": balance["total_cooked_mass_g"],
            "total_edible_mass_g": round(total_edible_g, 2),
            "total_raw_equivalent_mass_g": round(total_raw_equiv_g, 2),
            "unresolved_mass_g": balance["unresolved_mass_g"],
            "unresolved_percentage": balance["unresolved_percentage"],
            "percentage_sum": balance["percentage_sum"],
            "mass_balance_valid": balance["mass_balance_valid"],
        },
        "nutrients": summary,
        "atwater_validation": {
            "reported_kcal": reported_kcal,
            "atwater_4_4_9_kcal": atwater_kcal,
            "deviation_pct": kcal_diff_pct,
            "consistent": kcal_diff_pct <= 15.0,
        },
        "declared_allergens": sorted(allergens),
        "allergen_disclaimer": "Visual inspection cannot guarantee the absence of trace or hidden allergens.",
        "audit_trail": audit_trail,
    }


def validate_packaged_label(nutrients_per_100g: Dict[str, Optional[float]], serving_size_g: float) -> Dict[str, Any]:
    """Normalizes packaged nutrition values per 100g and per serving, and validates Atwater energy consistency."""
    p = float(nutrients_per_100g.get("protein_g") or 0.0)
    c = float(nutrients_per_100g.get("carbs_g") or 0.0)
    f = float(nutrients_per_100g.get("fat_g") or 0.0)
    kcal = float(nutrients_per_100g.get("energy_kcal") or 0.0)
    atwater = round(4.0 * p + 4.0 * c + 9.0 * f, 1)
    diff_pct = round(abs(kcal - atwater) / max(1.0, kcal) * 100.0, 2) if kcal > 0 else 0.0

    per_serving = {
        k: (round(v * (serving_size_g / 100.0), 2) if v is not None else None)
        for k, v in nutrients_per_100g.items()
    }
    inconsistencies = []
    if kcal > 0 and diff_pct > 18.0:
        inconsistencies.append(
            f"Declared energy ({kcal} kcal/100g) deviates {diff_pct}% from Atwater 4-4-9 estimate ({atwater} kcal/100g)."
        )
    if (nutrients_per_100g.get("saturated_fat_g") or 0.0) > f + 0.5:
        inconsistencies.append("Declared saturated fat exceeds total fat.")
    if (nutrients_per_100g.get("sugar_g") or 0.0) > c + 0.5:
        inconsistencies.append("Declared sugars exceed total carbohydrates.")

    return {
        "per_100g": nutrients_per_100g,
        "per_serving": per_serving,
        "serving_size_g": serving_size_g,
        "atwater_expected_kcal_per_100g": atwater,
        "energy_deviation_pct": diff_pct,
        "inconsistencies": inconsistencies,
        "label_consistent": len(inconsistencies) == 0,
    }
