import type { AnalysisResult } from '../types/piatto';

const BASE = '/api/v1';

async function handleJson<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const errText = await res.text();
    throw new Error(errText || `HTTP ${res.status}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  health: () => fetch(`${BASE}/health`).then(handleJson<Record<string, unknown>>),

  listDishes: () => fetch(`${BASE}/dishes`).then(handleJson<{
    dishes: { id: string; name: string; cuisine: string; region: string; dish_family: string; geometry_mode: string; typical_total_mass_g: number }[];
    ingredients: Record<string, { name: string; food_group: string; color_hex: string }>;
    cooking_methods: Record<string, { label: string; notes: string }>;
  }>),

  analyze: (formData: FormData) =>
    fetch(`${BASE}/analyze`, { method: 'POST', body: formData }).then(handleJson<AnalysisResult>),

  simulate: (payload: {
    dish_id: string;
    components: { ingredient_id: string; label?: string; mass_g: number }[];
    cooking_method: string;
    serving_scale: number;
    plate_diameter_cm?: number;
    kitchen_scale_g?: number | null;
    view_angles: string[];
  }) =>
    fetch(`${BASE}/simulate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }).then(handleJson<{
      is_simulation: boolean;
      simulation_notice: string;
      nutrition: AnalysisResult['nutrition'];
      spatial_3d: AnalysisResult['spatial_3d'];
    }>),

  compare: (left_dish_id: string, right_dish_id: string, normalize_per_100g: boolean) =>
    fetch(`${BASE}/compare`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ left_dish_id, right_dish_id, normalize_per_100g }),
    }).then(handleJson<Record<string, unknown>>),

  packagedCatalog: () => fetch(`${BASE}/packaged/catalog`).then(handleJson<{ items: Record<string, unknown>[] }>),
  lookupBarcode: (barcode: string) => fetch(`${BASE}/packaged/barcode/${encodeURIComponent(barcode)}`).then(handleJson<Record<string, unknown>>),
  parseLabel: (raw_text: string, serving_size_g: number) =>
    fetch(`${BASE}/packaged/parse-label`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ raw_text, serving_size_g }),
    }).then(handleJson<Record<string, unknown>>),

  encyclopedia: (q = '') => fetch(`${BASE}/encyclopedia?q=${encodeURIComponent(q)}`).then(handleJson<Record<string, unknown>>),

  getDiary: () => fetch(`${BASE}/diary`).then(handleJson<{ logs: Record<string, unknown>[]; summary: Record<string, number> }>),
  addDiary: (entry: Record<string, unknown>) =>
    fetch(`${BASE}/diary`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(entry),
    }).then(handleJson<Record<string, unknown>>),
  updateBeforeAfter: (logId: string, remaining_mass_g: number, waste_reason: string) =>
    fetch(`${BASE}/diary/${logId}/before-after`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ remaining_mass_g, waste_reason }),
    }).then(handleJson<Record<string, unknown>>),
  deleteDiary: (logId: string) => fetch(`${BASE}/diary/${logId}`, { method: 'DELETE' }).then(handleJson<Record<string, unknown>>),

  getInventory: () => fetch(`${BASE}/inventory`).then(handleJson<{ items: Record<string, unknown>[]; total_estimated_cost_inr: number; recipe_suggestions: Record<string, unknown>[] }>),
  addInventory: (item: Record<string, unknown>) =>
    fetch(`${BASE}/inventory`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(item),
    }).then(handleJson<Record<string, unknown>>),
  deleteInventory: (id: string) => fetch(`${BASE}/inventory/${id}`, { method: 'DELETE' }).then(handleJson<Record<string, unknown>>),

  submitCorrection: (payload: { twin_id?: string; correction_type: string; original_value: string; corrected_value: string }) =>
    fetch(`${BASE}/corrections`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }).then(handleJson<Record<string, unknown>>),

  researchBenchmarks: () => fetch(`${BASE}/research/benchmarks`).then(handleJson<Record<string, unknown>>),
};
