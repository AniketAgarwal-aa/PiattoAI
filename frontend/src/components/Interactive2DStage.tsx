import React, { useState } from 'react';
import { Scan, Grid, Layers, Info } from 'lucide-react';
import type { SpatialNode } from '../types/piatto';

interface Props {
  nodes: SpatialNode[];
  dishName: string;
  plateDiameterCm: number;
  uploadedPreviewUrl: string | null;
  selectedNodeId: string | null;
  onSelectNode: (nodeId: string | null) => void;
  classicMode?: boolean;
}

export const Interactive2DStage: React.FC<Props> = ({
  nodes,
  dishName,
  plateDiameterCm,
  uploadedPreviewUrl,
  selectedNodeId,
  onSelectNode,
  classicMode = false,
}) => {
  const [subView, setSubView] = useState<'segmentation' | 'exploded_2d'>('segmentation');

  return (
    <div className="rounded-xl overflow-hidden border border-[var(--border-soft)] bg-[var(--bg-surface)]">
      <div className="px-3 py-2 bg-[var(--bg-subtle)] border-b border-[var(--border-soft)] flex items-center justify-between gap-2 text-xs">
        <span className="font-semibold flex items-center gap-1.5">
          <Scan className="w-3.5 h-3.5 text-[var(--accent-terracotta)]" />
          {classicMode ? 'Classic 2D Structured View' : 'Interactive 2D Segmentation & Decomposition'}
        </span>
        {!classicMode && (
          <div className="flex rounded-lg overflow-hidden border border-[var(--border-soft)] bg-[var(--bg-surface)]">
            <button
              type="button"
              onClick={() => setSubView('segmentation')}
              className={`px-2.5 py-1 flex items-center gap-1 ${subView === 'segmentation' ? 'bg-[var(--accent-terracotta)] text-white' : ''}`}
            >
              <Grid className="w-3 h-3" /> Masks
            </button>
            <button
              type="button"
              onClick={() => setSubView('exploded_2d')}
              className={`px-2.5 py-1 flex items-center gap-1 ${subView === 'exploded_2d' ? 'bg-[var(--accent-terracotta)] text-white' : ''}`}
            >
              <Layers className="w-3 h-3" /> 2D Exploded
            </button>
          </div>
        )}
      </div>

      {subView === 'segmentation' ? (
        <div className="relative h-[380px] sm:h-[420px] flex items-center justify-center bg-[var(--bg-canvas)] p-4 overflow-hidden">
          {/* Interactive 2D Plate Container */}
          <div className="relative w-[320px] h-[320px] sm:w-[360px] sm:h-[360px] rounded-full border-2 border-dashed border-[var(--border-soft)] bg-[var(--bg-surface)] shadow-inner overflow-hidden">
            {uploadedPreviewUrl ? (
              <img src={uploadedPreviewUrl} alt={dishName} className="w-full h-full object-cover" />
            ) : (
              <div className="w-full h-full flex items-center justify-center">
                <div className="w-[88%] h-[88%] rounded-full border border-[var(--border-soft)] bg-[var(--bg-subtle)]/50" />
              </div>
            )}

            {/* Clickable 2D Component Segmentation Regions */}
            {nodes.map((node) => {
              const [x1, y1, x2, y2] = node.bbox_norm;
              const isSelected = selectedNodeId === node.node_id;
              const isInferred = node.epistemic_geometry === 'illustrative_volumetric';
              return (
                <button
                  key={node.node_id}
                  type="button"
                  onClick={() => onSelectNode(isSelected ? null : node.node_id)}
                  style={{
                    left: `${x1 * 100}%`,
                    top: `${y1 * 100}%`,
                    width: `${Math.max(14, (x2 - x1) * 100)}%`,
                    height: `${Math.max(14, (y2 - y1) * 100)}%`,
                    backgroundColor: `${node.color_hex}${isSelected ? 'cc' : '77'}`,
                    borderColor: isSelected ? '#1C1917' : isInferred ? '#D99B26' : node.color_hex,
                  }}
                  className={`absolute rounded-2xl border-2 transition-all flex flex-col items-center justify-center p-1 text-center shadow-sm ${
                    isInferred ? 'border-dashed' : 'border-solid'
                  } ${isSelected ? 'ring-2 ring-[var(--accent-terracotta)] scale-[1.03] z-20' : 'z-10 hover:scale-[1.02]'}`}
                >
                  <span className="px-1.5 py-0.5 rounded bg-black/70 text-white text-[10px] font-semibold leading-tight max-w-full truncate">
                    {node.label}
                  </span>
                  <span className="mt-0.5 px-1 rounded bg-white/85 text-[#1C1917] text-[9px] font-mono-sci">
                    {Math.round(node.reported_mass_g)}g
                  </span>
                </button>
              );
            })}
          </div>

          <div className="absolute bottom-2.5 left-3 right-3 flex justify-between text-[11px] text-[var(--text-secondary)]">
            <span>Plate scale: Ø {plateDiameterCm} cm</span>
            <span>Dashed borders = inferred/emulsified constituents</span>
          </div>
        </div>
      ) : (
        <div className="p-4 grid grid-cols-1 sm:grid-cols-2 gap-3 min-h-[380px] bg-[var(--bg-canvas)]">
          {nodes.map((node) => {
            const isSelected = selectedNodeId === node.node_id;
            return (
              <button
                key={node.node_id}
                type="button"
                onClick={() => onSelectNode(node.node_id)}
                className={`text-left p-3.5 rounded-xl border transition-all bg-[var(--bg-surface)] ${
                  isSelected
                    ? 'border-[var(--accent-terracotta)] ring-2 ring-[var(--accent-terracotta)]/25'
                    : 'border-[var(--border-soft)] hover:border-[var(--accent-olive)]'
                }`}
              >
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2 min-w-0">
                    <span className="w-4 h-4 rounded-full shrink-0 border border-black/15" style={{ backgroundColor: node.color_hex }} />
                    <span className="font-semibold text-sm truncate">{node.label}</span>
                  </div>
                  <span className="font-mono-sci text-xs font-semibold">{node.reported_mass_g} g</span>
                </div>
                <div className="mt-2 flex flex-wrap gap-1.5 text-[11px]">
                  <span className="px-2 py-0.5 rounded-full piatto-subtle">Vol: {node.volume_cm3} cm³</span>
                  <span className="px-2 py-0.5 rounded-full piatto-subtle">ρ: {node.density_g_cm3.mean} g/cm³</span>
                  <span className="px-2 py-0.5 rounded-full piatto-subtle">±{node.mass_uncertainty_pct}%</span>
                  <span className={`px-2 py-0.5 rounded-full font-medium ${
                    node.epistemic_geometry === 'illustrative_volumetric'
                      ? 'bg-[#D99B26]/15 text-[#9A6B12] dark:text-[#EBB344]'
                      : 'bg-[#4A5D3F]/15 text-[#384B2E] dark:text-[#9AB38C]'
                  }`}>
                    {node.visibility.replace(/_/g, ' ')}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      )}

      <div className="px-3 py-1.5 bg-[var(--bg-subtle)] text-[11px] text-[var(--text-secondary)] flex items-center gap-1.5">
        <Info className="w-3.5 h-3.5 shrink-0" />
        Click any food region or decomposed card to inspect evidence provenance and adjust mass in the simulator.
      </div>
    </div>
  );
};
