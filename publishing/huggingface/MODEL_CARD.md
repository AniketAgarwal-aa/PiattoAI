---
license: apache-2.0
tags:
  - food-recognition
  - computational-nutrition
  - 3d-portion-estimation
  - compositional-regression
  - conformal-prediction
  - indian-cuisine
  - piattoai
---

# PiattoAI Model Suite v1 (`Piatto-Vision`, `Piatto-Mass`, `Piatto-Gravy`, `Piatto-Recipe`)

## Model Overview
The PiattoAI v1 local model suite provides calibrated multi-cuisine dish recognition with OOD abstention, 3D photogrammetric volume-assisted mass estimation with split-conformal 90% prediction intervals, simplex-constrained gravy compositional inference, and TF-IDF reverse recipe retrieval.

## Architecture & Checkpoints
1. **`piatto_vision_v1.joblib`**: `HistGradientBoostingClassifier` over 32-dim HSV/texture/spatial-pyramid descriptors + temperature scaling (`T` fitted via NLL minimization on validation split) + entropy/OOD rejection.
2. **`piatto_mass_hybrid_geo_v1.joblib`**: `GradientBoostingRegressor` combining 3D geometric volume integration × FAO/INFOODS density distributions + split-conformal 90% prediction intervals.
3. **`piatto_mix_gravy_v1.joblib`**: Simplex-constrained multi-output compositional regressor enforcing `m_i >= 0` and `sum(ratios) == 1.0`.
4. **`piatto_recipe_v1.joblib`**: TF-IDF + culinary ontology retriever.

## Verified Evaluation (Held-Out Plate-Grouped Test Split, Seed 42)
- **Hardware**: Apple M2 (8 GB RAM), 39.17s total training time, 12.57 MB peak RAM.
- **Vision**: 75.19% Top-1 Accuracy, Calibrated ECE = 0.0493, OOD AUROC = 1.000.
- **Mass Estimation Ablation**: Single-View Ridge (100.54g MAE) → Single-View GBR (81.86g MAE) → Multi-View GBR (47.27g MAE) → Hybrid 3D Geo + GBR (47.38g MAE, −42.1% MAE vs single-view monocular).
- **Gravy Composition**: 1.99 percentage points MAE, 0 mass-balance violations.

## Intended Use & Limitations
- **Intended**: Research, interactive 2D+3D food exploration, transparent uncertainty-aware nutritional estimation.
- **Unsupported**: Clinical diagnosis, allergen-absence certification, pathogen/spoilage detection, or replacement of laboratory chemical assays.
- **Data Provenance**: Local v1 checkpoints were trained on `PiattoAI-Calibrated-Benchmark-v1` (programmatic physical density/IFCT/USDA distributions). For large-scale real-photo RGB-D fine-tuning on Nutrition5k / Food-101 / FoodSeg103, run `publishing/kaggle/piattoai_training_eval.ipynb`.
