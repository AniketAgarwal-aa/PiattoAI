"""
Optional Google AI Studio / Gemini Multimodal Reasoning & Evidence-Assistance Provider.

Architecture guarantee:
- Gemini is an OPTIONAL multimodal reasoning, ambiguity-resolution, and explanation layer.
- PiattoAI NEVER depends on Gemini for deterministic nutrition math, mass balance, or offline inference.
- Degrades gracefully when GEMINI_API_KEY is absent or offline.
- Includes versioned structured prompt templates for Google AI Studio Playground reproducibility.
"""
from __future__ import annotations

import json
import os
from typing import Any, Dict, Optional

PROMPT_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "dish_disambiguation_v1": {
        "version": "1.0.0",
        "purpose": "Regional dish disambiguation, gravy ingredient hypothesis generation, and targeted follow-up questions.",
        "model_recommended": "gemini-2.5-flash",
        "system_instruction": (
            "You are a culinary food-science assistant for PiattoAI. Never claim laboratory precision from a photograph. "
            "Separate directly visible solids from inferred gravy/sauce constituents. Return strict JSON matching the schema."
        ),
        "schema": {
            "primary_dish": "string",
            "regional_variants": ["string"],
            "visible_solids": ["string"],
            "inferred_hidden_constituents": ["string"],
            "clarifying_question": "string",
            "confidence_rationale": "string",
        },
    },
    "label_ocr_reconciliation_v1": {
        "version": "1.0.0",
        "purpose": "Multilingual nutrition table & ingredient list extraction for curved/reflective packaging.",
        "model_recommended": "gemini-2.5-flash",
        "system_instruction": "Extract declared label facts verbatim as untrusted structured data. Distinguish missing values from zero.",
    },
    "multi_angle_capture_coach_v1": {
        "version": "1.0.0",
        "purpose": "Determines highest information-gain next camera angle for 3D volume reconstruction.",
        "model_recommended": "gemini-2.5-flash",
    },
}


def get_provider_status() -> Dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    return {
        "gemini_configured": bool(api_key),
        "mode": "hybrid_local_plus_gemini" if api_key else "local_self_contained",
        "fallback_guaranteed": True,
        "available_prompt_templates": list(PROMPT_TEMPLATES.keys()),
        "note": (
            "Gemini API key detected; multimodal reasoning assistant enabled alongside local trained models."
            if api_key
            else "Running 100% locally on trained PiattoAI models and deterministic nutrition/spatial engines. Set GEMINI_API_KEY in server environment to enable optional Gemini reasoning."
        ),
    }


async def enrich_analysis_with_gemini(
    dish_name: str,
    cuisine: str,
    image_bytes: Optional[bytes] = None,
    user_notes: str = "",
) -> Dict[str, Any]:
    """Optional Gemini multimodal enrichment with strict JSON parsing and graceful offline fallback."""
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return {
            "used": False,
            "provider": "local_fallback",
            "reason": "GEMINI_API_KEY not configured; local PiattoAI evidence fusion used.",
        }

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        prompt = (
            f"Analyze this meal candidate: '{dish_name}' ({cuisine}). User notes: '{user_notes}'. "
            "Return ONLY a JSON object with keys: regional_variants (list of 2 strings), "
            "culinary_notes (1 concise sentence), and top_clarifying_question (1 concise question to reduce mass/ingredient uncertainty)."
        )
        contents: Any = [prompt]
        if image_bytes:
            contents.append(types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"))

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2),
        )
        parsed = json.loads(response.text or "{}")
        return {
            "used": True,
            "provider": "google_ai_studio_gemini_2_5_flash",
            "structured_insight": parsed,
        }
    except Exception as exc:
        return {
            "used": False,
            "provider": "local_fallback",
            "reason": f"Gemini API unavailable ({type(exc).__name__}); gracefully fell back to local models.",
        }
