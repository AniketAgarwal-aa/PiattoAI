import React, { useEffect, useState } from 'react';
import {
  Camera, Compass, FlaskConical, BookOpen, UtensilsCrossed, Barcode,
  Scale, Moon, Sun, Box, Layers, Sliders, CheckCircle2, AlertCircle,
  Upload, PlusCircle, Sparkles, RefreshCw, ChefHat
} from 'lucide-react';
import { api } from './lib/api';
import type { AnalysisResult, NavSection, VisualMode } from './types/piatto';
import { SpatialFoodStage3D } from './components/SpatialFoodStage3D';
import { Interactive2DStage } from './components/Interactive2DStage';
import {
  ComparisonLabView,
  DiaryLabView,
  EncyclopediaView,
  KitchenLabView,
  PackagedLabView,
  ResearchLabView,
} from './components/LabViews';

const NAV_ITEMS: { id: NavSection; label: string; icon: React.ComponentType<{ className?: string }> }[] = [
  { id: 'studio', label: '2D+3D Twin', icon: Box },
  { id: 'scanner', label: 'Scanner', icon: Camera },
  { id: 'compare', label: 'Compare Lab', icon: Scale },
  { id: 'packaged', label: 'Packaged OCR', icon: Barcode },
  { id: 'diary', label: 'Meal Diary', icon: UtensilsCrossed },
  { id: 'kitchen', label: 'Kitchen', icon: ChefHat },
  { id: 'encyclopedia', label: 'Encyclopedia', icon: BookOpen },
  { id: 'research', label: 'Research Lab', icon: FlaskConical },
];

export default function App() {
  const [nav, setNav] = useState<NavSection>('studio');
  const [visualMode, setVisualMode] = useState<VisualMode>('enhanced_3d');
  const [darkMode, setDarkMode] = useState(false);

  const [dishes, setDishes] = useState<{ id: string; name: string; cuisine: string; region: string; geometry_mode: string; typical_total_mass_g: number }[]>([]);
  const [cookingMethods, setCookingMethods] = useState<Record<string, { label: string; notes: string }>>({});
  const [analysis, setAnalysis] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [selectedNodeId, setSelectedNodeId] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'ingredients' | 'nutrition' | 'recipes' | 'evidence'>('ingredients');
  const [uploadedPreviewUrl, setUploadedPreviewUrl] = useState<string | null>(null);

  // Simulator state (hypothetical, never mutates diary)
  const [isSimulating, setIsSimulating] = useState(false);
  const [simScale, setSimScale] = useState(1.0);
  const [simMethod, setSimMethod] = useState('boiling_simmering');
  const [simMasses, setSimMasses] = useState<Record<string, number>>({});
  const [diaryToast, setDiaryToast] = useState<string | null>(null);

  // Scanner inputs
  const [scanFiles, setScanFiles] = useState<File[]>([]);
  const [scanAngles, setScanAngles] = useState('top_down,oblique_45');
  const [scanPlateCm, setScanPlateCm] = useState<string>('28');
  const [scanScaleG, setScanScaleG] = useState<string>('');
  const [scanHint, setScanHint] = useState<string>('');
  const [scanUseGemini, setScanUseGemini] = useState(false);

  useEffect(() => {
    document.documentElement.classList.toggle('dark', darkMode);
  }, [darkMode]);

  useEffect(() => {
    api.listDishes().then((d) => {
      setDishes(d.dishes || []);
      setCookingMethods(d.cooking_methods || {});
    });
    runPresetAnalysis('gourmet_smash_burger');
  }, []);

  const syncSimFromAnalysis = (res: AnalysisResult) => {
    setSimScale(1.0);
    setSimMethod(res.nutrition.cooking_method);
    const m: Record<string, number> = {};
    res.spatial_3d.nodes.forEach((n) => { m[n.node_id] = n.reported_mass_g; });
    setSimMasses(m);
    setIsSimulating(false);
    setSelectedNodeId(res.spatial_3d.nodes[0]?.node_id || null);
  };

  const runPresetAnalysis = async (dishId: string) => {
    setLoading(true);
    setError(null);
    setUploadedPreviewUrl(null);
    try {
      const fd = new FormData();
      fd.append('dish_hint', dishId);
      fd.append('view_angles', 'top_down,oblique_45');
      const res = await api.analyze(fd);
      setAnalysis(res);
      syncSimFromAnalysis(res);
      setNav('studio');
    } catch (e: any) {
      setError(e?.message || 'Failed to analyze dish.');
    } finally {
      setLoading(false);
    }
  };

  const runScannerUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      const fd = new FormData();
      scanFiles.forEach((f) => fd.append('files', f));
      if (scanHint) fd.append('dish_hint', scanHint);
      fd.append('view_angles', scanAngles);
      if (scanPlateCm) fd.append('plate_diameter_cm', scanPlateCm);
      if (scanScaleG) fd.append('kitchen_scale_g', scanScaleG);
      fd.append('use_gemini_enrichment', String(scanUseGemini));

      if (scanFiles[0]) {
        setUploadedPreviewUrl(URL.createObjectURL(scanFiles[0]));
      } else {
        setUploadedPreviewUrl(null);
      }

      const res = await api.analyze(fd);
      setAnalysis(res);
      syncSimFromAnalysis(res);
      setNav('studio');
    } catch (err: any) {
      setError(err?.message || 'Analysis failed.');
    } finally {
      setLoading(false);
    }
  };

  const applySimulation = async (nextScale = simScale, nextMethod = simMethod, nextMasses = simMasses) => {
    if (!analysis) return;
    setIsSimulating(true);
    try {
      const comps = analysis.spatial_3d.nodes.map((n) => ({
        ingredient_id: n.ingredient_id,
        label: n.label,
        mass_g: nextMasses[n.node_id] ?? n.reported_mass_g,
      }));
      const sim = await api.simulate({
        dish_id: analysis.dish.id,
        components: comps,
        cooking_method: nextMethod,
        serving_scale: nextScale,
        plate_diameter_cm: analysis.spatial_3d.plate_diameter_cm,
        view_angles: analysis.spatial_3d.views_used,
      });
      setAnalysis((prev) => prev ? { ...prev, nutrition: sim.nutrition, spatial_3d: sim.spatial_3d } : prev);
    } catch (e: any) {
      setError(e?.message || 'Simulation failed.');
    }
  };

  const logCurrentMeal = async () => {
    if (!analysis) return;
    const n = analysis.nutrition.nutrients;
    await api.addDiary({
      twin_id: analysis.digital_twin_meta?.twin_id,
      dish_name: analysis.dish.name,
      meal_category: 'lunch',
      consumption_status: 'consumed',
      consumed_fraction: 1.0,
      initial_mass_g: analysis.nutrition.mass_balance.total_cooked_mass_g,
      energy_kcal: n.energy_kcal?.value ?? 0,
      protein_g: n.protein_g?.value ?? 0,
      carbs_g: n.carbs_g?.value ?? 0,
      fat_g: n.fat_g?.value ?? 0,
      fiber_g: n.fiber_g?.value ?? 0,
      sodium_mg: n.sodium_mg?.value ?? 0,
      notes: isSimulating ? 'Logged from simulated portion' : 'Logged from PiattoAI scan',
    });
    setDiaryToast(`Logged "${analysis.dish.name}" to your Meal Diary.`);
    setTimeout(() => setDiaryToast(null), 3500);
  };

  const use3D = visualMode === 'auto' || visualMode === 'enhanced_3d' || visualMode === 'spatial_analysis';
  const selectedNode = analysis?.spatial_3d.nodes.find((n) => n.node_id === selectedNodeId) || null;

  return (
    <div className="min-h-screen flex flex-col">
      {/* Top Editorial Navigation Bar */}
      <header className="sticky top-0 z-40 border-b border-[var(--border-soft)] bg-[var(--bg-surface)]/95 backdrop-blur-md">
        <div className="max-w-[1440px] mx-auto px-4 py-2.5 flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5">
            <img src="/favicon.svg" alt="PiattoAI logo" className="w-8 h-8 rounded-lg" />
            <div>
              <div className="font-display font-bold text-lg leading-none tracking-tight">PiattoAI</div>
              <div className="text-[10px] text-[var(--text-secondary)] tracking-wide">Every plate. Fully understood.</div>
            </div>
          </div>

          <nav className="hidden lg:flex items-center gap-1" aria-label="Primary navigation">
            {NAV_ITEMS.map(({ id, label, icon: Icon }) => (
              <button
                key={id}
                type="button"
                onClick={() => setNav(id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-medium flex items-center gap-1.5 transition ${
                  nav === id
                    ? 'bg-[var(--accent-terracotta)] text-white'
                    : 'text-[var(--text-secondary)] hover:bg-[var(--bg-subtle)] hover:text-[var(--text-primary)]'
                }`}
              >
                <Icon className="w-3.5 h-3.5" /> {label}
              </button>
            ))}
          </nav>

          <div className="flex items-center gap-2">
            <select
              aria-label="Visualization mode"
              value={visualMode}
              onChange={(e) => setVisualMode(e.target.value as VisualMode)}
              className="text-xs px-2.5 py-1.5 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] font-medium"
            >
              <option value="enhanced_3d">Enhanced 3D</option>
              <option value="spatial_analysis">Spatial Analysis 3D</option>
              <option value="interactive_2d">Interactive 2D</option>
              <option value="classic_2d">Classic 2D</option>
              <option value="auto">Auto (Device-Optimized)</option>
            </select>

            <button
              type="button"
              onClick={() => setDarkMode((d) => !d)}
              aria-label="Toggle theme"
              className="p-2 rounded-lg border border-[var(--border-soft)] hover:bg-[var(--bg-subtle)]"
            >
              {darkMode ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
            </button>
          </div>
        </div>

        {/* Mobile / Tablet horizontal nav */}
        <div className="lg:hidden flex overflow-x-auto gap-1 px-3 pb-2">
          {NAV_ITEMS.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              type="button"
              onClick={() => setNav(id)}
              className={`px-2.5 py-1 rounded-full text-xs font-medium whitespace-nowrap flex items-center gap-1 ${
                nav === id ? 'bg-[var(--accent-terracotta)] text-white' : 'piatto-subtle'
              }`}
            >
              <Icon className="w-3 h-3" /> {label}
            </button>
          ))}
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 max-w-[1440px] w-full mx-auto px-4 py-5 space-y-5">
        {error && (
          <div className="p-3 rounded-xl bg-red-500/10 border border-red-500/30 text-red-700 dark:text-red-300 text-xs flex items-center gap-2">
            <AlertCircle className="w-4 h-4 shrink-0" /> {error}
          </div>
        )}
        {diaryToast && (
          <div className="p-3 rounded-xl bg-[#4A5D3F]/15 border border-[#4A5D3F]/30 text-[#34462A] dark:text-[#A4C194] text-xs flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 shrink-0" /> {diaryToast}
          </div>
        )}

        {/* ==================== 2D + 3D FOOD DIGITAL TWIN STUDIO ==================== */}
        {nav === 'studio' && (
          <div className="space-y-4">
            {/* Dish Preset Exploration Strip */}
            <div className="flex items-center gap-2 overflow-x-auto pb-1">
              <span className="text-xs font-semibold text-[var(--text-secondary)] shrink-0 flex items-center gap-1">
                <Compass className="w-3.5 h-3.5" /> Explore Plate:
              </span>
              {dishes.map((d) => (
                <button
                  key={d.id}
                  type="button"
                  onClick={() => runPresetAnalysis(d.id)}
                  className={`px-3 py-1.5 rounded-full text-xs font-medium whitespace-nowrap border transition ${
                    analysis?.dish.id === d.id
                      ? 'bg-[var(--text-primary)] text-[var(--bg-surface)] border-[var(--text-primary)]'
                      : 'border-[var(--border-soft)] bg-[var(--bg-surface)] hover:border-[var(--accent-terracotta)]'
                  }`}
                >
                  {d.name.split('(')[0].trim()}
                </button>
              ))}
            </div>

            {loading && <div className="piatto-card p-8 text-center text-sm">Running PiattoAI multimodal vision, 3D volume integration, and deterministic nutrition...</div>}

            {analysis && !loading && (
              <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
                {/* Left 7 cols: Interactive 2D/3D Stage + Live Simulator */}
                <div className="xl:col-span-7 space-y-4">
                  <div className="piatto-card p-4 space-y-3">
                    <div className="flex flex-wrap items-start justify-between gap-2">
                      <div>
                        <div className="flex flex-wrap items-center gap-2">
                          <h1 className="text-2xl font-bold">{analysis.dish.name}</h1>
                          <span className="text-xs px-2.5 py-0.5 rounded-full piatto-subtle font-medium">
                            {analysis.dish.cuisine} · {analysis.dish.region}
                          </span>
                        </div>
                        <div className="text-xs text-[var(--text-secondary)] mt-1 flex flex-wrap gap-3">
                          <span>Confidence: <strong className="font-mono-sci">{Math.round(analysis.vision.calibrated_confidence * 100)}%</strong> (calibrated)</span>
                          <span>Method: <strong>{analysis.spatial_3d.measurement_label}</strong></span>
                          <span>Latency: <strong className="font-mono-sci">{analysis.total_latency_ms} ms</strong></span>
                        </div>
                      </div>
                      <button
                        type="button"
                        onClick={logCurrentMeal}
                        className="px-3.5 py-2 rounded-lg bg-[var(--accent-olive)] text-white text-xs font-semibold flex items-center gap-1.5 hover:opacity-95"
                      >
                        <PlusCircle className="w-4 h-4" /> Log to Meal Diary
                      </button>
                    </div>

                    {/* Central 3D or 2D Stage */}
                    {use3D ? (
                      <SpatialFoodStage3D
                        nodes={analysis.spatial_3d.nodes}
                        geometryMode={analysis.spatial_3d.geometry_mode}
                        plateDiameterCm={analysis.spatial_3d.plate_diameter_cm}
                        selectedNodeId={selectedNodeId}
                        onSelectNode={setSelectedNodeId}
                        spatialWireframe={visualMode === 'spatial_analysis'}
                        darkMode={darkMode}
                      />
                    ) : (
                      <Interactive2DStage
                        nodes={analysis.spatial_3d.nodes}
                        dishName={analysis.dish.name}
                        plateDiameterCm={analysis.spatial_3d.plate_diameter_cm}
                        uploadedPreviewUrl={uploadedPreviewUrl}
                        selectedNodeId={selectedNodeId}
                        onSelectNode={setSelectedNodeId}
                        classicMode={visualMode === 'classic_2d'}
                      />
                    )}

                    {/* Selected Component Callout */}
                    {selectedNode && (
                      <div className="p-3.5 rounded-xl piatto-subtle flex flex-wrap items-center justify-between gap-3 text-xs">
                        <div className="flex items-center gap-2.5">
                          <span className="w-4 h-4 rounded-full border border-black/20" style={{ backgroundColor: selectedNode.color_hex }} />
                          <div>
                            <div className="font-semibold text-sm">{selectedNode.label}</div>
                            <div className="text-[var(--text-secondary)]">
                              Epistemic geometry: <strong>{selectedNode.epistemic_geometry.replace(/_/g, ' ')}</strong> · Density: {selectedNode.density_g_cm3.mean} ± {selectedNode.density_g_cm3.std} g/cm³ ({selectedNode.density_g_cm3.source})
                            </div>
                          </div>
                        </div>
                        <div className="flex gap-3 font-mono-sci">
                          <span>Vol: <strong>{selectedNode.volume_cm3} cm³</strong></span>
                          <span>Mass: <strong>{selectedNode.reported_mass_g} g</strong> (±{selectedNode.mass_uncertainty_pct}%)</span>
                        </div>
                      </div>
                    )}

                    <p className="text-[11px] text-[var(--text-secondary)]">{analysis.spatial_3d.scientific_notice}</p>
                  </div>

                  {/* Live Digital Twin Simulator */}
                  <div className="piatto-card p-4 space-y-3">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <h2 className="text-base font-semibold flex items-center gap-2">
                        <Sliders className="w-4 h-4 text-[var(--accent-terracotta)]" /> Interactive Composition & Cooking Simulator
                      </h2>
                      {isSimulating && (
                        <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-amber-500/15 text-amber-700 dark:text-amber-300 font-medium">
                          Hypothetical Simulation · Real Diary Untouched
                        </span>
                      )}
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                      <div className="p-3 rounded-lg piatto-subtle">
                        <div className="flex justify-between mb-1">
                          <span className="font-medium">Serving Size Scale</span>
                          <span className="font-mono-sci font-semibold">{simScale.toFixed(2)}×</span>
                        </div>
                        <input
                          type="range"
                          min={0.5}
                          max={2.0}
                          step={0.05}
                          value={simScale}
                          onChange={(e) => {
                            const v = Number(e.target.value);
                            setSimScale(v);
                            applySimulation(v, simMethod, simMasses);
                          }}
                          className="w-full"
                        />
                      </div>
                      <div className="p-3 rounded-lg piatto-subtle">
                        <label className="block font-medium mb-1">Cooking Transformation Method</label>
                        <select
                          value={simMethod}
                          onChange={(e) => {
                            setSimMethod(e.target.value);
                            applySimulation(simScale, e.target.value, simMasses);
                          }}
                          className="w-full px-2 py-1 rounded border border-[var(--border-soft)] bg-[var(--bg-surface)] text-xs"
                        >
                          {Object.entries(cookingMethods).map(([k, v]) => (
                            <option key={k} value={k}>{v.label}</option>
                          ))}
                        </select>
                      </div>
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                      {analysis.spatial_3d.nodes.map((node) => (
                        <div key={node.node_id} className="p-2.5 rounded-lg border border-[var(--border-soft)] flex items-center justify-between gap-2">
                          <span className="truncate font-medium">{node.label}</span>
                          <div className="flex items-center gap-2 shrink-0">
                            <input
                              type="range"
                              min={0}
                              max={Math.max(250, Math.round(node.reported_mass_g * 2))}
                              value={Math.round(simMasses[node.node_id] ?? node.reported_mass_g)}
                              onChange={(e) => {
                                const next = { ...simMasses, [node.node_id]: Number(e.target.value) };
                                setSimMasses(next);
                                applySimulation(simScale, simMethod, next);
                              }}
                              className="w-20"
                            />
                            <span className="font-mono-sci w-12 text-right">{Math.round(simMasses[node.node_id] ?? node.reported_mass_g)}g</span>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                {/* Right 5 cols: Scientific Intelligence & Evidence Inspector */}
                <div className="xl:col-span-5 space-y-4">
                  {/* Top Summary KPI Cards with 90% Prediction Intervals */}
                  <div className="grid grid-cols-2 gap-3">
                    <div className="piatto-card p-3.5">
                      <div className="text-xs text-[var(--text-secondary)]">Energy (90% CI)</div>
                      <div className="text-2xl font-bold font-mono-sci text-[var(--accent-terracotta)]">
                        {analysis.nutrition.nutrients.energy_kcal?.value} <span className="text-xs font-normal">kcal</span>
                      </div>
                      <div className="text-[11px] font-mono-sci text-[var(--text-secondary)]">
                        [{analysis.nutrition.nutrients.energy_kcal?.low_90} – {analysis.nutrition.nutrients.energy_kcal?.high_90}] kcal
                      </div>
                    </div>
                    <div className="piatto-card p-3.5">
                      <div className="text-xs text-[var(--text-secondary)]">Cooked Mass (Conformal 90%)</div>
                      <div className="text-2xl font-bold font-mono-sci">
                        {analysis.nutrition.mass_balance.total_cooked_mass_g} <span className="text-xs font-normal">g</span>
                      </div>
                      <div className="text-[11px] font-mono-sci text-[var(--text-secondary)]">
                        Vol: {analysis.spatial_3d.total_estimated_volume_cm3} cm³ · ML PI: [{analysis.mass_estimation.conformal_90_interval_g[0]}–{analysis.mass_estimation.conformal_90_interval_g[1]}]g
                      </div>
                    </div>
                  </div>

                  {/* Macro Split Strip */}
                  <div className="piatto-card p-3.5 grid grid-cols-4 gap-2 text-center">
                    {[
                      ['Protein', analysis.nutrition.nutrients.protein_g, 'g', '#4A5D3F'],
                      ['Carbs', analysis.nutrition.nutrients.carbs_g, 'g', '#D99B26'],
                      ['Fat', analysis.nutrition.nutrients.fat_g, 'g', '#C85A32'],
                      ['Fiber', analysis.nutrition.nutrients.fiber_g, 'g', '#7A916E'],
                    ].map(([lbl, stat, unit, col]) => (
                      <div key={String(lbl)} className="p-2 rounded-lg piatto-subtle">
                        <div className="text-[11px] text-[var(--text-secondary)]">{String(lbl)}</div>
                        <div className="font-mono-sci font-bold text-base" style={{ color: String(col) }}>
                          {(stat as any)?.value ?? '—'}{String(unit)}
                        </div>
                        <div className="text-[10px] font-mono-sci text-[var(--text-secondary)]">
                          ±{(stat as any)?.std ?? 0}
                        </div>
                      </div>
                    ))}
                  </div>

                  {/* Deep Inspection Tabs */}
                  <div className="piatto-card overflow-hidden">
                    <div className="flex border-b border-[var(--border-soft)] bg-[var(--bg-subtle)] text-xs font-semibold">
                      {[
                        ['ingredients', 'Ingredients'],
                        ['nutrition', 'Micronutrients'],
                        ['recipes', 'Recipes'],
                        ['evidence', 'Evidence'],
                      ].map(([id, label]) => (
                        <button
                          key={id}
                          type="button"
                          onClick={() => setActiveTab(id as any)}
                          className={`flex-1 py-2.5 text-center border-b-2 transition ${
                            activeTab === id
                              ? 'border-[var(--accent-terracotta)] text-[var(--accent-terracotta)] bg-[var(--bg-surface)]'
                              : 'border-transparent text-[var(--text-secondary)]'
                          }`}
                        >
                          {label}
                        </button>
                      ))}
                    </div>

                    <div className="p-4 space-y-3 max-h-[470px] overflow-y-auto text-xs">
                      {activeTab === 'ingredients' && (
                        <>
                          <div className="flex justify-between text-[11px] text-[var(--text-secondary)] pb-1 border-b border-[var(--border-soft)]">
                            <span>Mass Balance: {analysis.nutrition.mass_balance.mass_balance_valid ? 'Reconciled (100%)' : 'Unreconciled'}</span>
                            <span>Raw Equiv: {analysis.nutrition.mass_balance.total_raw_equivalent_mass_g}g</span>
                          </div>
                          {analysis.nutrition.audit_trail.map((item, idx) => {
                            const node = analysis.spatial_3d.nodes[idx];
                            const isSel = node && selectedNodeId === node.node_id;
                            return (
                              <button
                                key={`${item.ingredient_id}_${idx}`}
                                type="button"
                                onClick={() => node && setSelectedNodeId(node.node_id)}
                                className={`w-full text-left p-3 rounded-xl border transition ${
                                  isSel ? 'border-[var(--accent-terracotta)] bg-[var(--bg-subtle)]' : 'border-[var(--border-soft)] hover:bg-[var(--bg-subtle)]/50'
                                }`}
                              >
                                <div className="flex justify-between items-center gap-2">
                                  <div className="flex items-center gap-2 min-w-0">
                                    <span className="w-3 h-3 rounded-full shrink-0" style={{ backgroundColor: item.color_hex }} />
                                    <span className="font-semibold truncate">{item.label}</span>
                                  </div>
                                  <span className="font-mono-sci font-semibold shrink-0">{item.cooked_mass_g}g ({item.percentage}%)</span>
                                </div>
                                <div className="mt-1.5 flex flex-wrap gap-1.5 text-[10px] text-[var(--text-secondary)]">
                                  <span className="px-1.5 py-0.5 rounded bg-[var(--bg-canvas)] border border-[var(--border-soft)]">{item.visibility.replace(/_/g, ' ')}</span>
                                  <span>{item.energy_kcal} kcal · P {item.protein_g}g · C {item.carbs_g}g · F {item.fat_g}g</span>
                                </div>
                                <div className="mt-1 text-[10px] text-[var(--text-secondary)]">Source: {item.source_reference}</div>
                              </button>
                            );
                          })}
                        </>
                      )}

                      {activeTab === 'nutrition' && (
                        <div className="space-y-2">
                          <div className="p-2.5 rounded-lg piatto-subtle flex justify-between">
                            <span>Atwater 4-4-9 Cross-Check</span>
                            <span className="font-mono-sci font-semibold">
                              {analysis.nutrition.atwater_validation.atwater_4_4_9_kcal} kcal (Δ {analysis.nutrition.atwater_validation.deviation_pct}%)
                            </span>
                          </div>
                          <div className="grid grid-cols-2 gap-2">
                            {Object.entries(analysis.nutrition.nutrients).map(([k, stat]) => (
                              <div key={k} className="p-2 rounded-lg border border-[var(--border-soft)] flex justify-between">
                                <span className="capitalize text-[var(--text-secondary)]">{k.replace(/_/g, ' ')}</span>
                                <span className="font-mono-sci font-semibold">{stat.value !== null ? stat.value : 'Missing'}</span>
                              </div>
                            ))}
                          </div>
                          <p className="text-[11px] text-amber-700 dark:text-amber-300 pt-1">
                            Allergens: {analysis.nutrition.declared_allergens.join(', ') || 'None inferred'} — {analysis.nutrition.allergen_disclaimer}
                          </p>
                        </div>
                      )}

                      {activeTab === 'recipes' && (
                        <div className="space-y-3">
                          <div className="font-semibold">Plausible Recipe Candidates</div>
                          {analysis.dish.recipe_candidates.map((rc) => (
                            <div key={rc.title} className="p-3 rounded-xl piatto-subtle space-y-1">
                              <div className="flex justify-between font-semibold">
                                <span>{rc.title}</span>
                                <span className="font-mono-sci text-[var(--accent-olive)]">{Math.round(rc.match_score * 100)}% fit</span>
                              </div>
                              <div className="text-[11px] text-[var(--text-secondary)]">{rc.region}</div>
                              <p className="text-[11px]">{rc.notes}</p>
                            </div>
                          ))}

                          <div className="font-semibold pt-2">Targeted Clarifying Questions (Information Gain)</div>
                          {analysis.dish.clarifying_questions.map((q) => (
                            <div key={q.id} className="p-3 rounded-xl border border-[var(--border-soft)] space-y-1">
                              <div className="font-medium">{q.question}</div>
                              <div className="text-[11px] text-[var(--accent-terracotta)]">Impact: {q.impact}</div>
                            </div>
                          ))}
                        </div>
                      )}

                      {activeTab === 'evidence' && (
                        <div className="space-y-3">
                          <div className="p-3 rounded-xl piatto-subtle space-y-1">
                            <div className="font-semibold">Models Invoked</div>
                            <div className="font-mono-sci text-[11px]">{analysis.evidence_graph.models_invoked.join(' → ')}</div>
                          </div>
                          <div className="p-3 rounded-xl border border-[var(--border-soft)] space-y-1">
                            <div className="font-semibold">Directly Observed Solids</div>
                            <p className="text-[var(--text-secondary)]">{analysis.evidence_graph.epistemic_breakdown.directly_observed.join(', ') || 'None'}</p>
                            <div className="font-semibold pt-1.5">Inferred Hidden / Emulsified Constituents</div>
                            <p className="text-[var(--text-secondary)]">{analysis.evidence_graph.epistemic_breakdown.inferred_hidden_or_emulsified.join(', ') || 'None'}</p>
                          </div>
                          {analysis.spatial_3d.recommended_next_views.length > 0 && (
                            <div className="p-3 rounded-xl border border-[var(--accent-saffron)]/40 bg-[var(--accent-saffron)]/5 space-y-1.5">
                              <div className="font-semibold flex items-center gap-1.5">
                                <Layers className="w-3.5 h-3.5 text-[var(--accent-saffron)]" /> Multi-Angle Capture Recommendations
                              </div>
                              {analysis.spatial_3d.recommended_next_views.map((v) => (
                                <div key={v.angle} className="text-[11px]">
                                  <strong>{v.angle}</strong> (−{v.expected_uncertainty_reduction_pct}% uncertainty): {v.reason}
                                </div>
                              ))}
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* ==================== UNIVERSAL MULTIMODAL SCANNER ==================== */}
        {nav === 'scanner' && (
          <form onSubmit={runScannerUpload} className="max-w-3xl mx-auto piatto-card p-6 space-y-5">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-2xl font-bold">Universal Multimodal & Multi-Angle Scanner</h2>
                <p className="text-xs text-[var(--text-secondary)] mt-1">
                  Upload 1 or more angles (Top-down, 45° Oblique, Side, Cross-section). Automatic blur/exposure scoring, duplicate dHash filtering, 2D segmentation, and 3D volume integration.
                </p>
              </div>
              <Camera className="w-8 h-8 text-[var(--accent-terracotta)] shrink-0" />
            </div>

            <label className="block p-8 rounded-xl border-2 border-dashed border-[var(--border-soft)] hover:border-[var(--accent-terracotta)] text-center cursor-pointer bg-[var(--bg-canvas)] transition">
              <Upload className="w-7 h-7 mx-auto text-[var(--accent-terracotta)] mb-2" />
              <div className="text-sm font-semibold">Select Meal Photographs (JPEG / PNG / WEBP)</div>
              <div className="text-xs text-[var(--text-secondary)] mt-1">
                {scanFiles.length > 0 ? `${scanFiles.length} image(s) queued: ${scanFiles.map((f) => f.name).join(', ')}` : 'Supports single-view or multi-angle capture'}
              </div>
              <input
                type="file"
                accept="image/jpeg,image/png,image/webp"
                multiple
                onChange={(e) => setScanFiles(Array.from(e.target.files || []))}
                className="hidden"
              />
            </label>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
              <div>
                <label className="block font-semibold mb-1">Captured Angles (comma-separated)</label>
                <input value={scanAngles} onChange={(e) => setScanAngles(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)]" />
              </div>
              <div>
                <label className="block font-semibold mb-1">Optional Dish Hint (or Auto-Detect)</label>
                <select value={scanHint} onChange={(e) => setScanHint(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)]">
                  <option value="">Auto-detect via Piatto-Vision v1</option>
                  {dishes.map((d) => <option key={d.id} value={d.id}>{d.name}</option>)}
                </select>
              </div>
              <div>
                <label className="block font-semibold mb-1">Plate Diameter Reference (cm)</label>
                <input type="number" step="0.5" value={scanPlateCm} onChange={(e) => setScanPlateCm(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] font-mono-sci" />
              </div>
              <div>
                <label className="block font-semibold mb-1">Optional Kitchen Scale Weight (g)</label>
                <input type="number" placeholder="Leave blank for geometric estimate" value={scanScaleG} onChange={(e) => setScanScaleG(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-[var(--border-soft)] bg-[var(--bg-canvas)] font-mono-sci" />
              </div>
            </div>

            <label className="flex items-center gap-2 text-xs p-3 rounded-lg piatto-subtle cursor-pointer">
              <input type="checkbox" checked={scanUseGemini} onChange={(e) => setScanUseGemini(e.target.checked)} />
              <Sparkles className="w-4 h-4 text-[var(--accent-saffron)]" />
              <span>Enable optional Google AI Studio / Gemini multimodal reasoning (gracefully falls back to local models if offline)</span>
            </label>

            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-[var(--accent-terracotta)] text-white font-semibold text-sm flex items-center justify-center gap-2 hover:opacity-95"
            >
              {loading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Box className="w-4 h-4" />}
              {loading ? 'Analyzing Meal & Building 3D Twin...' : 'Analyze Meal & Construct 2D+3D Digital Twin'}
            </button>
          </form>
        )}

        {nav === 'compare' && <ComparisonLabView dishes={dishes} />}
        {nav === 'packaged' && <PackagedLabView />}
        {nav === 'diary' && <DiaryLabView />}
        {nav === 'kitchen' && <KitchenLabView onInspectDish={runPresetAnalysis} />}
        {nav === 'encyclopedia' && <EncyclopediaView onInspectDish={runPresetAnalysis} />}
        {nav === 'research' && <ResearchLabView />}
      </main>

      <footer className="border-t border-[var(--border-soft)] py-3 px-4 text-center text-[11px] text-[var(--text-secondary)]">
        PiattoAI v2.0 · Scientifically Grounded 2D+3D Food Intelligence · Photographic estimates are calibrated probabilistic models, not laboratory chemical assays.
      </footer>
    </div>
  );
}
