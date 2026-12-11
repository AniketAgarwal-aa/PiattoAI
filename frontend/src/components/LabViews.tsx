import React, { useEffect, useState } from 'react';
import {
  Barcode, BookOpen, FlaskConical, Scale, Trash2, Plus, Search,
  Utensils, AlertTriangle, CheckCircle2, Sparkles, Database, Cpu
} from 'lucide-react';
import { api } from '../lib/api';

/* ==================== 1. FOOD COMPARISON LABORATORY ==================== */
export const ComparisonLabView: React.FC<{
  dishes: { id: string; name: string; cuisine: string }[];
}> = ({ dishes }) => {
  const [leftId, setLeftId] = useState('paneer_butter_masala');
  const [rightId, setRightId] = useState('south_indian_thali');
  const [per100, setPer100] = useState(true);
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const runCompare = async () => {
    setLoading(true);
    try {
      setResult(await api.compare(leftId, rightId, per100));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { runCompare(); }, [leftId, rightId, per100]);

  return (
    <div className="space-y-4">
      <div className="piatto-card p-4 flex flex-wrap items-end gap-3">
        <div className="flex-1 min-w-[200px]">
          <label className="block text-xs font-medium text-[var(--text-secondary)] mb-1">Dish A</label>
          <select value={leftId} onChange={(e) => setLeftId(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm">
            {dishes.map((d) => <option key={d.id} value={d.id}>{d.name} ({d.cuisine})</option>)}
          </select>
        </div>
        <div className="flex-1 min-w-[200px]">
          <label className="block text-xs font-medium text-[var(--text-secondary)] mb-1">Dish B</label>
          <select value={rightId} onChange={(e) => setRightId(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm">
            {dishes.map((d) => <option key={d.id} value={d.id}>{d.name} ({d.cuisine})</option>)}
          </select>
        </div>
        <label className="flex items-center gap-2 text-xs font-medium px-3 py-2.5 rounded-lg piatto-subtle cursor-pointer">
          <input type="checkbox" checked={per100} onChange={(e) => setPer100(e.target.checked)} />
          Normalize per 100g cooked
        </label>
      </div>

      {loading && <p className="text-xs text-[var(--text-secondary)]">Computing normalized comparison...</p>}
      {result && (
        <div className="piatto-card p-5 space-y-4">
          <div className="flex flex-wrap justify-between items-center gap-2 border-b border-[var(--border-soft)] pb-3">
            <div>
              <h3 className="text-lg font-semibold">{result.left.name} vs. {result.right.name}</h3>
              <p className="text-xs text-[var(--text-secondary)]">
                Basis: <span className="font-mono-sci font-semibold">{result.normalized_basis}</span> · Serving masses: {result.left.mass_g}g vs {result.right.mass_g}g
              </p>
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-[var(--text-secondary)] border-b border-[var(--border-soft)]">
                  <th className="py-2">Nutrient</th>
                  <th className="py-2 text-right">{result.left.name}</th>
                  <th className="py-2 text-right">{result.right.name}</th>
                  <th className="py-2 text-right">Delta (B − A)</th>
                </tr>
              </thead>
              <tbody>
                {result.nutrient_deltas.map((row: any) => (
                  <tr key={row.nutrient} className="border-b border-[var(--border-soft)]/50">
                    <td className="py-2 font-medium capitalize">{row.nutrient.replace(/_/g, ' ')}</td>
                    <td className="py-2 text-right font-mono-sci">{row.left}</td>
                    <td className="py-2 text-right font-mono-sci">{row.right}</td>
                    <td className={`py-2 text-right font-mono-sci font-semibold ${row.delta_right_minus_left > 0 ? 'text-[var(--accent-terracotta)]' : 'text-[var(--accent-olive)]'}`}>
                      {row.delta_right_minus_left > 0 ? `+${row.delta_right_minus_left}` : row.delta_right_minus_left}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="text-[11px] text-[var(--text-secondary)]">
            PiattoAI does not assign an arbitrary universal health score; inspect macro, micronutrient, sodium, and serving-size trade-offs directly.
          </p>
        </div>
      )}
    </div>
  );
};

/* ==================== 2. PACKAGED FOOD & LABEL OCR ==================== */
export const PackagedLabView: React.FC = () => {
  const [catalog, setCatalog] = useState<any[]>([]);
  const [barcode, setBarcode] = useState('8901058851427');
  const [lookupRes, setLookupRes] = useState<any>(null);
  const [ocrText, setOcrText] = useState('Energy 432 kcal\nProtein 8.5 g\nTotal Carbohydrate 64.0 g\nTotal Sugar 5.2 g\nDietary Fibre 3.4 g\nTotal Fat 15.8 g\nSaturated Fat 7.1 g\nSodium 890 mg');
  const [servingG, setServingG] = useState(70);
  const [ocrRes, setOcrRes] = useState<any>(null);

  useEffect(() => {
    api.packagedCatalog().then((d) => setCatalog(d.items || []));
    api.lookupBarcode('8901058851427').then(setLookupRes);
  }, []);

  const searchBarcode = async (code = barcode) => {
    setBarcode(code);
    setLookupRes(await api.lookupBarcode(code));
  };

  const runOcrParse = async () => {
    setOcrRes(await api.parseLabel(ocrText, servingG));
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <div className="piatto-card p-5 space-y-4">
        <div className="flex items-center gap-2">
          <Barcode className="w-5 h-5 text-[var(--accent-terracotta)]" />
          <h3 className="text-lg font-semibold">Barcode & Open Food Facts Lookup</h3>
        </div>
        <div className="flex gap-2">
          <input
            value={barcode}
            onChange={(e) => setBarcode(e.target.value)}
            placeholder="Enter EAN-13 / UPC barcode..."
            className="flex-1 px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm font-mono-sci"
          />
          <button type="button" onClick={() => searchBarcode()} className="px-4 py-2 rounded-lg bg-[var(--accent-terracotta)] text-white text-sm font-medium">
            Lookup
          </button>
        </div>
        <div className="flex flex-wrap gap-1.5">
          {catalog.map((item) => (
            <button
              key={item.barcode}
              type="button"
              onClick={() => searchBarcode(item.barcode)}
              className="text-xs px-2.5 py-1 rounded-full piatto-subtle hover:border-[var(--accent-terracotta)]"
            >
              {item.brand}: {item.product_name.split(' ').slice(0, 3).join(' ')}
            </button>
          ))}
        </div>

        {lookupRes?.found && (
          <div className="p-4 rounded-xl piatto-subtle space-y-3 text-sm">
            <div className="flex justify-between items-start gap-2">
              <div>
                <div className="font-semibold text-base">{lookupRes.product.product_name}</div>
                <div className="text-xs text-[var(--text-secondary)]">
                  {lookupRes.product.brand} · Serving: {lookupRes.product.serving_size_g}g · Source: {lookupRes.product.source}
                </div>
              </div>
              <span className={`px-2 py-0.5 rounded-full text-[11px] font-medium ${lookupRes.normalized_nutrition.label_consistent ? 'bg-[#4A5D3F]/15 text-[#4A5D3F]' : 'bg-amber-500/20 text-amber-700'}`}>
                {lookupRes.normalized_nutrition.label_consistent ? 'Atwater Valid' : 'Label Deviation'}
              </span>
            </div>
            <div className="grid grid-cols-4 gap-2 text-center">
              {(['energy_kcal', 'protein_g', 'carbs_g', 'fat_g'] as const).map((k) => (
                <div key={k} className="p-2 rounded-lg bg-[var(--bg-surface)] border border-[var(--border-soft)]">
                  <div className="text-[10px] uppercase text-[var(--text-secondary)]">{k.replace('_kcal', '').replace('_g', '')}</div>
                  <div className="font-mono-sci font-semibold">{lookupRes.normalized_nutrition.per_serving[k] ?? '—'}</div>
                  <div className="text-[10px] text-[var(--text-secondary)]">per srv</div>
                </div>
              ))}
            </div>
            <div>
              <div className="text-xs font-semibold mb-1">Declared Ingredients (Weight Order)</div>
              <p className="text-xs text-[var(--text-secondary)]">{(lookupRes.product.ingredients_ordered || []).join(', ')}</p>
            </div>
            <p className="text-[11px] text-[var(--text-secondary)]">{lookupRes.label_ordering_notice}</p>
          </div>
        )}
      </div>

      <div className="piatto-card p-5 space-y-4">
        <h3 className="text-lg font-semibold">Editable Nutrition Label OCR Parser & Validator</h3>
        <p className="text-xs text-[var(--text-secondary)]">
          Paste or edit OCR text from a curved or regional package label. Values are parsed strictly as untrusted numeric fields and checked via Atwater 4-4-9 energy balance.
        </p>
        <textarea
          rows={6}
          value={ocrText}
          onChange={(e) => setOcrText(e.target.value)}
          className="w-full p-3 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-xs font-mono-sci"
        />
        <div className="flex items-center gap-3">
          <label className="text-xs font-medium">Serving size (g):</label>
          <input type="number" value={servingG} onChange={(e) => setServingG(Number(e.target.value))} className="w-24 px-2 py-1.5 rounded border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm font-mono-sci" />
          <button type="button" onClick={runOcrParse} className="ml-auto px-4 py-2 rounded-lg bg-[var(--accent-olive)] text-white text-sm font-medium">
            Parse & Validate
          </button>
        </div>

        {ocrRes && (
          <div className="p-4 rounded-xl piatto-subtle space-y-2 text-xs">
            <div className="flex items-center justify-between">
              <span className="font-semibold">Atwater Expected: {ocrRes.validation.atwater_expected_kcal_per_100g} kcal/100g</span>
              <span className={ocrRes.validation.label_consistent ? 'text-[var(--accent-olive)] font-semibold' : 'text-amber-600 font-semibold'}>
                Deviation: {ocrRes.validation.energy_deviation_pct}%
              </span>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {Object.entries(ocrRes.extracted_per_100g).map(([k, v]) => (
                <div key={k} className="p-2 rounded bg-[var(--bg-surface)] border border-[var(--border-soft)]">
                  <div className="text-[10px] text-[var(--text-secondary)]">{k}</div>
                  <div className="font-mono-sci font-semibold">{v !== null ? String(v) : 'Missing'}</div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

/* ==================== 3. NUTRITION DIARY & BEFORE/AFTER ==================== */
export const DiaryLabView: React.FC = () => {
  const [data, setData] = useState<{ logs: any[]; summary: Record<string, number> }>({ logs: [], summary: {} });

  const load = () => api.getDiary().then(setData);
  useEffect(() => { load(); }, []);

  const updateLeftover = async (logId: string, remG: number) => {
    await api.updateBeforeAfter(logId, remG, remG > 0 ? 'Leftover portion recorded' : '');
    load();
  };

  const removeLog = async (logId: string) => {
    await api.deleteDiary(logId);
    load();
  };

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 sm:grid-cols-5 gap-3">
        {[
          ['Consumed Energy', `${data.summary.energy_kcal ?? 0} kcal`],
          ['Protein', `${data.summary.protein_g ?? 0} g`],
          ['Carbs', `${data.summary.carbs_g ?? 0} g`],
          ['Fat', `${data.summary.fat_g ?? 0} g`],
          ['Recorded Leftovers', `${data.summary.total_waste_g ?? 0} g`],
        ].map(([label, val]) => (
          <div key={label} className="piatto-card p-3.5">
            <div className="text-xs text-[var(--text-secondary)]">{label}</div>
            <div className="text-lg font-semibold font-mono-sci mt-1">{val}</div>
          </div>
        ))}
      </div>

      <div className="piatto-card p-5 space-y-3">
        <h3 className="text-lg font-semibold">Meal History & Before-and-After Consumption Tracker</h3>
        {data.logs.length === 0 ? (
          <p className="text-sm text-[var(--text-secondary)] py-6 text-center">
            No meals logged yet. Analyze any dish in the Studio and click "Log to Meal Diary" to track real consumption and leftovers.
          </p>
        ) : (
          <div className="space-y-3">
            {data.logs.map((log) => (
              <div key={log.id} className="p-4 rounded-xl piatto-subtle flex flex-wrap items-center justify-between gap-4">
                <div>
                  <div className="font-semibold text-sm">{log.dish_name}</div>
                  <div className="text-xs text-[var(--text-secondary)]">
                    {log.meal_category} · Status: {log.consumption_status} · Initial: {log.initial_mass_g}g · Consumed: {Math.round(log.consumed_fraction * 100)}%
                  </div>
                  <div className="text-xs font-mono-sci mt-1">
                    {Math.round(log.energy_kcal * log.consumed_fraction)} kcal · P {Math.round(log.protein_g * log.consumed_fraction)}g · C {Math.round(log.carbs_g * log.consumed_fraction)}g · F {Math.round(log.fat_g * log.consumed_fraction)}g
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <div className="text-xs">
                    <label className="block text-[10px] text-[var(--text-secondary)]">After-Meal Leftovers ({log.remaining_mass_g}g)</label>
                    <input
                      type="range"
                      min={0}
                      max={Math.round(log.initial_mass_g)}
                      value={Math.round(log.remaining_mass_g)}
                      onChange={(e) => updateLeftover(log.id, Number(e.target.value))}
                      className="w-32"
                    />
                  </div>
                  <button type="button" onClick={() => removeLog(log.id)} aria-label="Delete meal log" className="p-2 rounded-lg hover:bg-red-500/15 text-red-600">
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

/* ==================== 4. SMART KITCHEN INVENTORY ==================== */
export const KitchenLabView: React.FC<{ onInspectDish: (dishId: string) => void }> = ({ onInspectDish }) => {
  const [inv, setInv] = useState<{ items: any[]; total_estimated_cost_inr: number; recipe_suggestions: any[] }>({ items: [], total_estimated_cost_inr: 0, recipe_suggestions: [] });
  const [name, setName] = useState('');
  const [qty, setQty] = useState(500);
  const [cost, setCost] = useState(120);

  const load = () => api.getInventory().then(setInv);
  useEffect(() => { load(); }, []);

  const addItem = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    await api.addInventory({ item_name: name.trim(), quantity_g: qty, estimated_cost_inr: cost, category: 'Pantry' });
    setName('');
    load();
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
      <div className="lg:col-span-2 piatto-card p-5 space-y-4">
        <div className="flex justify-between items-center">
          <h3 className="text-lg font-semibold">Kitchen Inventory & Grocery Budget</h3>
          <span className="font-mono-sci text-sm font-semibold px-3 py-1 rounded-full piatto-subtle">
            Est. Stock Value: ₹{inv.total_estimated_cost_inr}
          </span>
        </div>

        <form onSubmit={addItem} className="flex flex-wrap gap-2">
          <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Add pantry/fridge item (e.g., Basmati Rice)..." className="flex-1 min-w-[180px] px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm" />
          <input type="number" value={qty} onChange={(e) => setQty(Number(e.target.value))} className="w-24 px-2 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm font-mono-sci" title="Quantity (g)" />
          <input type="number" value={cost} onChange={(e) => setCost(Number(e.target.value))} className="w-24 px-2 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] text-sm font-mono-sci" title="Cost (INR)" />
          <button type="submit" className="px-4 py-2 rounded-lg bg-[var(--accent-terracotta)] text-white text-sm font-medium flex items-center gap-1">
            <Plus className="w-4 h-4" /> Add
          </button>
        </form>

        <div className="divide-y divide-[var(--border-soft)]">
          {inv.items.map((item) => (
            <div key={item.id} className="py-3 flex items-center justify-between gap-2 text-sm">
              <div>
                <div className="font-medium">{item.item_name}</div>
                <div className="text-xs text-[var(--text-secondary)]">
                  {item.category} · {item.quantity_g} {item.unit} · ₹{item.estimated_cost_inr} · {item.storage_guidance}
                </div>
              </div>
              <button type="button" onClick={() => api.deleteInventory(item.id).then(load)} className="p-1.5 text-red-600 hover:bg-red-500/10 rounded">
                <Trash2 className="w-4 h-4" />
              </button>
            </div>
          ))}
        </div>
      </div>

      <div className="piatto-card p-5 space-y-3">
        <h3 className="text-lg font-semibold flex items-center gap-2">
          <Utensils className="w-4 h-4 text-[var(--accent-olive)]" /> Cook From Your Kitchen
        </h3>
        <p className="text-xs text-[var(--text-secondary)]">Dishes matched directly against your current pantry ingredients.</p>
        <div className="space-y-2.5">
          {inv.recipe_suggestions.map((s) => (
            <div key={s.dish_id} className="p-3 rounded-xl piatto-subtle space-y-1.5">
              <div className="flex justify-between items-center text-sm font-semibold">
                <span>{s.name}</span>
                <span className="font-mono-sci text-xs text-[var(--accent-olive)]">{s.coverage_pct}% match</span>
              </div>
              <div className="text-xs text-[var(--text-secondary)]">Matched: {s.matched_components.join(', ')}</div>
              <button type="button" onClick={() => onInspectDish(s.dish_id)} className="text-xs font-semibold text-[var(--accent-terracotta)] hover:underline">
                Simulate in 3D Digital Twin →
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

/* ==================== 5. ENCYCLOPEDIA & LEARNING CHALLENGES ==================== */
export const EncyclopediaView: React.FC<{ onInspectDish: (dishId: string) => void }> = ({ onInspectDish }) => {
  const [query, setQuery] = useState('');
  const [data, setData] = useState<any>(null);
  const [quizAnswer, setQuizAnswer] = useState<string | null>(null);

  useEffect(() => {
    api.encyclopedia(query).then(setData);
  }, [query]);

  return (
    <div className="space-y-4">
      <div className="piatto-card p-4 flex items-center gap-3">
        <Search className="w-4 h-4 text-[var(--text-secondary)]" />
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search multilingual dishes & ingredients (English, हिन्दी, தமிழ், తెలుగు, বাংলা, Italiano, 日本語)..."
          className="flex-1 bg-transparent text-sm outline-none"
        />
      </div>

      {/* Educational Food Science Challenge (Isolated from personal nutrition logs) */}
      <div className="piatto-card p-5 border-l-4 border-l-[var(--accent-saffron)] space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-base font-semibold flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-[var(--accent-saffron)]" /> Culinary Science Discovery Challenge
          </h3>
          <span className="text-[11px] px-2 py-0.5 rounded-full piatto-subtle">Educational Mode · Separate from Diary</span>
        </div>
        <p className="text-sm">
          A 250g bowl of Paneer Butter Masala and 250g of Tofu Tikka Masala look nearly identical from a top-down photo. Which nutrient shifts most dramatically if the cubes are paneer instead of firm tofu?
        </p>
        <div className="flex flex-wrap gap-2">
          {['Dietary Fiber', 'Saturated Fat & Cholesterol', 'Vitamin C', 'Total Carbohydrate'].map((opt) => (
            <button
              key={opt}
              type="button"
              onClick={() => setQuizAnswer(opt)}
              className={`px-3 py-1.5 rounded-lg text-xs font-medium border transition ${
                quizAnswer === opt
                  ? opt === 'Saturated Fat & Cholesterol'
                    ? 'bg-[#4A5D3F] text-white border-[#4A5D3F]'
                    : 'bg-amber-600 text-white border-amber-600'
                  : 'border-[var(--border-soft)] hover:bg-[var(--bg-subtle)]'
              }`}
            >
              {opt}
            </button>
          ))}
        </div>
        {quizAnswer && (
          <p className="text-xs text-[var(--text-secondary)]">
            {quizAnswer === 'Saturated Fat & Cholesterol'
              ? 'Correct! Paneer contains ~13.1g saturated fat and 65mg cholesterol per 100g, whereas firm tofu has ~1.3g saturated fat and 0mg cholesterol — which is why PiattoAI asks a clarifying question instead of guessing.'
              : 'Look closer at dairy vs soy lipids: paneer has ~10× more saturated fat per 100g than firm tofu, making protein-identity confirmation high information-gain.'}
          </p>
        )}
      </div>

      {data && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {data.dishes.map((d: any) => (
            <div key={d.id} className="piatto-card p-4 flex flex-col justify-between gap-3">
              <div>
                <div className="flex justify-between items-start gap-2">
                  <h4 className="font-semibold text-base">{d.name}</h4>
                  <span className="text-[11px] px-2 py-0.5 rounded-full piatto-subtle shrink-0">{d.cuisine}</span>
                </div>
                <p className="text-xs text-[var(--text-secondary)] mt-0.5">{d.region} · {d.dish_family}</p>
                <div className="mt-2 flex flex-wrap gap-1">
                  {Object.entries(d.local_names || {}).map(([lang, txt]) => (
                    <span key={lang} className="text-[11px] px-2 py-0.5 rounded bg-[var(--bg-subtle)]">
                      {lang}: {String(txt)}
                    </span>
                  ))}
                </div>
              </div>
              <button type="button" onClick={() => onInspectDish(d.id)} className="w-full py-2 rounded-lg border border-[var(--border-soft)] hover:border-[var(--accent-terracotta)] text-xs font-semibold">
                Open 2D + 3D Digital Twin
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

/* ==================== 6. RESEARCH LABORATORY & BENCHMARKS ==================== */
export const ResearchLabView: React.FC = () => {
  const [bench, setBench] = useState<any>(null);

  useEffect(() => {
    api.researchBenchmarks().then(setBench);
  }, []);

  if (!bench?.benchmark_report) {
    return <div className="piatto-card p-6 text-sm">Loading verified ML benchmark reports...</div>;
  }

  const rep = bench.benchmark_report;
  const vis = rep.models.piatto_vision;
  const mass = rep.models.piatto_mass_volume;
  const gravy = rep.models.piatto_gravy_mix;

  return (
    <div className="space-y-5">
      <div className="piatto-card p-5 border-l-4 border-l-[var(--accent-olive)] space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-lg font-semibold flex items-center gap-2">
            <Cpu className="w-5 h-5 text-[var(--accent-olive)]" /> Verified Local Apple M2 Training & Evaluation Ledger
          </h3>
          <span className="font-mono-sci text-xs px-2.5 py-1 rounded-full piatto-subtle">
            Peak RAM: {rep.hardware.peak_training_ram_mb} MB · Duration: {rep.hardware.total_pipeline_duration_sec}s
          </span>
        </div>
        <p className="text-xs text-[var(--text-secondary)]">{rep.data_provenance_disclosure}</p>
      </div>

      {/* Key Metrics Grid */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
        <div className="piatto-card p-4">
          <div className="text-xs text-[var(--text-secondary)]">Piatto-Vision Top-1 / Top-3</div>
          <div className="text-xl font-semibold font-mono-sci mt-1">
            {(vis.metrics.top1_accuracy * 100).toFixed(1)}% / {(vis.metrics.top3_accuracy * 100).toFixed(1)}%
          </div>
          <div className="text-[11px] text-[var(--text-secondary)] mt-1">
            Calibrated ECE: {vis.metrics.ece_calibrated} (T={vis.metrics.temperature}) · OOD AUROC: {vis.metrics.ood_auroc}
          </div>
        </div>
        <div className="piatto-card p-4">
          <div className="text-xs text-[var(--text-secondary)]">Multi-View 3D Geo Mass Reduction</div>
          <div className="text-xl font-semibold font-mono-sci mt-1 text-[var(--accent-olive)]">
            −{mass.multiview_geo_mae_reduction_pct}% MAE
          </div>
          <div className="text-[11px] text-[var(--text-secondary)] mt-1">
            Single-view {mass.ablation_comparison[1].mae_g}g → Hybrid 3D {mass.ablation_comparison[3].mae_g}g
          </div>
        </div>
        <div className="piatto-card p-4">
          <div className="text-xs text-[var(--text-secondary)]">Gravy Compositional MAE</div>
          <div className="text-xl font-semibold font-mono-sci mt-1">
            {gravy.metrics.compositional_mae_pct_points}% pts
          </div>
          <div className="text-[11px] text-[var(--text-secondary)] mt-1">
            Mass-balance violations: {gravy.metrics.mass_balance_violations} (Simplex verified)
          </div>
        </div>
        <div className="piatto-card p-4">
          <div className="text-xs text-[var(--text-secondary)]">Warm Inference Latency</div>
          <div className="text-xl font-semibold font-mono-sci mt-1">
            {vis.metrics.median_latency_ms} ms
          </div>
          <div className="text-[11px] text-[var(--text-secondary)] mt-1">
            p95: {vis.metrics.p95_latency_ms} ms on Apple M2 CPU
          </div>
        </div>
      </div>

      {/* Ablation Study Table */}
      <div className="piatto-card p-5 space-y-3">
        <h4 className="font-semibold text-base flex items-center gap-2">
          <Scale className="w-4 h-4 text-[var(--accent-terracotta)]" /> Quantitative Mass Estimation Ablation Study (Held-Out Plate-Grouped Test)
        </h4>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="text-left text-xs text-[var(--text-secondary)] border-b border-[var(--border-soft)]">
                <th className="py-2">Model / Ablation</th>
                <th className="py-2 text-right">MAE (g)</th>
                <th className="py-2 text-right">Median AE (g)</th>
                <th className="py-2 text-right">RMSE (g)</th>
                <th className="py-2 text-right">MAPE (%)</th>
                <th className="py-2 text-right">90% Conformal Coverage</th>
              </tr>
            </thead>
            <tbody>
              {mass.ablation_comparison.map((row: any) => (
                <tr key={row.method} className="border-b border-[var(--border-soft)]/50">
                  <td className="py-2 font-medium">{row.method}</td>
                  <td className="py-2 text-right font-mono-sci font-semibold">{row.mae_g}</td>
                  <td className="py-2 text-right font-mono-sci">{row.median_ae_g}</td>
                  <td className="py-2 text-right font-mono-sci">{row.rmse_g}</td>
                  <td className="py-2 text-right font-mono-sci">{row.mape_pct}%</td>
                  <td className="py-2 text-right font-mono-sci">{(row.empirical_90_coverage * 100).toFixed(1)}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Dataset Registry */}
      <div className="piatto-card p-5 space-y-3">
        <h4 className="font-semibold text-base flex items-center gap-2">
          <Database className="w-4 h-4 text-[var(--accent-olive)]" /> Dataset Registry, Licensing & Provenance
        </h4>
        <div className="overflow-x-auto">
          <table className="w-full text-xs">
            <thead>
              <tr className="text-left text-[var(--text-secondary)] border-b border-[var(--border-soft)]">
                <th className="py-2">Dataset</th>
                <th className="py-2">License</th>
                <th className="py-2">Annotations</th>
                <th className="py-2">Status</th>
              </tr>
            </thead>
            <tbody>
              {(bench.dataset_registry?.external_datasets || []).map((ds: any) => (
                <tr key={ds.id} className="border-b border-[var(--border-soft)]/50">
                  <td className="py-2 font-semibold">{ds.official_name}</td>
                  <td className="py-2">{ds.license}</td>
                  <td className="py-2 text-[var(--text-secondary)]">{(ds.annotation_types || []).join(', ')}</td>
                  <td className="py-2 font-mono-sci">{ds.local_status}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

// Keep icon imports clean
export const _unusedIcons = { BookOpen, FlaskConical, AlertTriangle, CheckCircle2 };
