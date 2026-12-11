export type VisualMode = 'auto' | 'enhanced_3d' | 'spatial_analysis' | 'interactive_2d' | 'classic_2d';

export type NavSection =
  | 'studio'
  | 'scanner'
  | 'compare'
  | 'packaged'
  | 'diary'
  | 'kitchen'
  | 'encyclopedia'
  | 'research';

export interface SpatialNode {
  node_id: string;
  ingredient_id: string;
  label: string;
  shape_3d: string;
  layer_order: number;
  position_3d: [number, number, number];
  radius_cm: number;
  height_cm: number;
  volume_cm3: number;
  density_g_cm3: { mean: number; std: number; min: number; max: number; source: string };
  geometric_mass_g: number;
  reported_mass_g: number;
  mass_uncertainty_pct: number;
  color_hex: string;
  visibility: string;
  epistemic_geometry: 'measured' | 'reconstructed_estimated' | 'illustrative_volumetric';
  bbox_norm: [number, number, number, number];
  is_explodable: boolean;
}

export interface NutrientStat {
  value: number | null;
  low_90: number | null;
  high_90: number | null;
  std: number | null;
  status: string;
}

export interface AuditIngredient {
  ingredient_id: string;
  label: string;
  cooked_mass_g: number;
  edible_mass_g: number;
  raw_equivalent_mass_g: number;
  mass_std_g: number;
  percentage: number;
  visibility: string;
  provenance: string;
  source_reference: string;
  density_g_cm3: { mean: number; std: number; source: string };
  color_hex: string;
  energy_kcal: number | null;
  protein_g: number | null;
  carbs_g: number | null;
  fat_g: number | null;
  fiber_g: number | null;
  sodium_mg: number | null;
}

export interface AnalysisResult {
  dish: {
    id: string;
    name: string;
    alt_names: string[];
    local_names: Record<string, string>;
    cuisine: string;
    region: string;
    dish_family: string;
    similar_dishes: string[];
    clarifying_questions: { id: string; question: string; impact: string }[];
    recipe_candidates: { title: string; region: string; match_score: number; notes: string }[];
  };
  vision: {
    primary_dish_id: string;
    candidates: { dish_id: string; name: string; probability: number; cuisine: string }[];
    calibrated_confidence: number;
    is_ood: boolean;
    ood_entropy: number;
    model_version: string;
    latency_ms: number;
  };
  image_quality_reports: {
    filename: string;
    angle: string;
    dhash: string;
    is_duplicate: boolean;
    quality: {
      overall_quality_score: number;
      quality_status: string;
      brightness: number;
      sharpness_score: number;
      issues: string[];
      guidance: string[];
    };
  }[];
  pixel_segments_2d: {
    region_id: string;
    bbox_norm: [number, number, number, number];
    area_fraction: number;
    dominant_color_hex: string;
    segmentation_confidence: number;
  }[];
  spatial_3d: {
    geometry_mode: string;
    plate_diameter_cm: number;
    measurement_method: string;
    measurement_label: string;
    relative_volume_uncertainty_pct: number;
    views_used: string[];
    multi_view_active: boolean;
    total_estimated_volume_cm3: number;
    total_geometric_mass_g: number;
    supports_exploded_view: boolean;
    supports_cross_section: boolean;
    scientific_notice: string;
    recommended_next_views: { angle: string; reason: string; expected_uncertainty_reduction_pct: number }[];
    nodes: SpatialNode[];
  };
  mass_estimation: {
    deterministic_total_g: number;
    ml_hybrid_estimate_g: number;
    conformal_90_interval_g: [number, number];
    kitchen_scale_override_g: number | null;
  };
  nutrition: {
    cooking_method: string;
    cooking_method_label: string;
    cooking_notes: string;
    serving_scale: number;
    mass_balance: {
      total_cooked_mass_g: number;
      total_edible_mass_g: number;
      total_raw_equivalent_mass_g: number;
      unresolved_mass_g: number;
      unresolved_percentage: number;
      percentage_sum: number;
      mass_balance_valid: boolean;
    };
    nutrients: Record<string, NutrientStat>;
    atwater_validation: {
      reported_kcal: number;
      atwater_4_4_9_kcal: number;
      deviation_pct: number;
      consistent: boolean;
    };
    declared_allergens: string[];
    allergen_disclaimer: string;
    audit_trail: AuditIngredient[];
  };
  evidence_graph: {
    input_mode: string;
    duplicate_views_filtered: number;
    duplicate_warnings: string[];
    measurement_hierarchy: string;
    models_invoked: string[];
    epistemic_breakdown: {
      directly_observed: string[];
      partially_occluded: string[];
      inferred_hidden_or_emulsified: string[];
    };
  };
  gemini_enrichment: { used: boolean; provider: string; reason?: string; structured_insight?: Record<string, unknown> };
  total_latency_ms: number;
  digital_twin_meta?: { twin_id: string; version: number; updated_at: string };
}
