# PiattoAI — Every Plate. Fully Understood.

**PiattoAI** is a scientifically grounded, multimodal **2D + 3D Food Intelligence, Computer Vision, Computational Nutrition, and Spatial Digital Twin Platform** engineered for worldwide cuisines with deep regional Indian coverage.

## Core Capabilities

- **Interactive 2D + 3D Food Digital Twin (`Three.js WebGL` + `Interactive 2D Canvas`)**:
  - Seamless 5-mode visualization switcher: `Enhanced 3D`, `Spatial Analysis 3D`, `Interactive 2D`, `Classic 2D`, and `Auto (Device-Optimized)`.
  - Interactive 3D raycast component selection, **Exploded Layer View** slider (burgers, pizzas, cakes, sushi, thalis), **Cross-Section Clipping Plane**, and calibrated ceramic plate scale ring.
  - Strict epistemic separation between directly observed/reconstructed solids and translucent **illustrative volumetric** layers for emulsified gravies, oils, and dissolved constituents.
- **Universal Multimodal & Multi-Angle Scanner**:
  - Single or multi-view image uploads (`top_down`, `oblique_45`, `side`, `cross_section`), real pixel-level quality scoring (blur, brightness, exposure, contrast), perceptual `dHash` duplicate view filtering, 2D color-texture segmentation, plate-diameter calibration, and optional kitchen-scale override.
- **Deterministic Computational Nutrition & Mass-Balance Engine**:
  - Grounded in curated **IFCT 2017 (ICMR-NIN)**, **INDB 2024**, **USDA FoodData Central**, and **FAO/INFOODS** density distributions.
  - Enforces physical mass-balance (`m_i >= 0`, `Σm_i + m_unresolved = m_total_cooked`), propagates mass + composition variance into **90% prediction intervals**, applies cooking yield/retention factors, distinguishes missing values from zero, and runs Atwater 4-4-9 consistency validation.
- **Packaged Food Intelligence**:
  - Local verified Indian/global cache + live **Open Food Facts API v2** lookup, multilingual nutrition-panel OCR parser, per-100g/per-serving normalization, and energy-balance validation.
- **Meal Diary, Before/After Leftovers, Smart Kitchen & Comparison Lab**:
  - SQLite-persisted consumption logs with before-and-after leftover sliders, food waste tracking, pantry inventory with INR cost estimation and recipe matching, normalized dish comparison, multilingual encyclopedia, and an isolated educational science challenge.
- **Genuine Local ML Suite & Research Laboratory**:
  - Live dashboard displaying verified Apple M2 training curves, held-out plate-grouped ablations, temperature-scaled calibration, conformal 90% coverage, dataset licensing registry, and Google AI Studio prompt templates.

## Verified Local Benchmarks (Apple M2, 8 GB RAM)

All models were trained locally in **39.17s** with **12.57 MB peak RAM** on leakage-free plate-grouped splits (`PiattoAI-Calibrated-Benchmark-v1`, seed 42):

| Model / Ablation | Key Verified Metric |
|---|---|
| `Piatto-Vision v1` (32-dim HSV/Texture + Temp Scaling) | **75.19% Top-1**, ECE **0.0493**, OOD AUROC **1.000** |
| Mass Baseline: Single-View Ridge | **100.54 g MAE** |
| Mass Single-View GBR (Monocular) | **81.86 g MAE** |
| Mass Multi-View GBR (Top + Side) | **47.27 g MAE** |
| `Piatto-Mass Hybrid` (3D Geo Volume × Density + GBR + Conformal) | **47.38 g MAE (−42.1% vs Single-View)** |
| `Piatto-Mix / Gravy v1` (Simplex Compositional Regressor) | **1.99% pts MAE**, **0 mass-balance violations** |

## Quick Start (macOS / Linux / WSL)

```bash
# 1. Start both FastAPI backend (port 8000) and Vite frontend (port 5173)
chmod +x scripts/start_piattoai.sh
./scripts/start_piattoai.sh

# 2. Run automated test suite
.venv/bin/pytest -v tests/test_piattoai_backend.py

# 3. Retrain local ML suite and refresh benchmark ledger
.venv/bin/python ml/training/train_all_models.py
```

## Optional Google AI Studio / Gemini Integration

PiattoAI runs **100% locally** without any paid API dependency. To enable optional Gemini 2.5 Flash multimodal disambiguation alongside local models, set `GEMINI_API_KEY` in your server environment.

## Scientific Honesty & Limitations

- Photographs are **never** equivalent to laboratory chemical analysis.
- Visual inspection cannot guarantee the absence of trace allergens, pathogens, spoilage, or exact dissolved sugar/oil quantities.
- Large-scale photographic RGB-D training (Food-101, FoodSeg103, Nutrition5k) is prepared for cloud GPU execution in `publishing/kaggle/piattoai_training_eval.ipynb` and `ml/cloud_training/`.
