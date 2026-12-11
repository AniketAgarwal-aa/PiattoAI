import React, { useEffect, useRef, useState } from 'react';
import * as THREE from 'three';
import { Layers, Scissors, RotateCcw, Eye, Sparkles } from 'lucide-react';
import type { SpatialNode } from '../types/piatto';

interface Props {
  nodes: SpatialNode[];
  geometryMode: string;
  plateDiameterCm: number;
  selectedNodeId: string | null;
  onSelectNode: (nodeId: string | null) => void;
  spatialWireframe?: boolean;
  darkMode?: boolean;
}

function buildNodeMesh(
  node: SpatialNode,
  clippingPlane: THREE.Plane | null,
  spatialWireframe: boolean
): THREE.Group {
  const group = new THREE.Group();
  group.userData = { nodeId: node.node_id };

  const scale = 0.22; // cm -> Three.js world units
  const r = Math.max(0.28, node.radius_cm * scale);
  const h = Math.max(0.08, node.height_cm * scale);
  const isIllustrative = node.epistemic_geometry === 'illustrative_volumetric';

  const baseColor = new THREE.Color(node.color_hex || '#C85A32');
  const mat = new THREE.MeshStandardMaterial({
    color: baseColor,
    roughness: isIllustrative ? 0.35 : 0.68,
    metalness: isIllustrative ? 0.08 : 0.04,
    transparent: isIllustrative,
    opacity: isIllustrative ? 0.58 : 1.0,
    wireframe: spatialWireframe,
    side: THREE.DoubleSide,
    clippingPlanes: clippingPlane ? [clippingPlane] : [],
    clipShadows: true,
  });

  const addMesh = (geo: THREE.BufferGeometry, yOff = 0, xOff = 0, zOff = 0, customMat?: THREE.Material) => {
    const m = new THREE.Mesh(geo, customMat || mat);
    m.position.set(xOff, yOff, zOff);
    m.castShadow = !isIllustrative;
    m.receiveShadow = true;
    m.userData = { nodeId: node.node_id };
    group.add(m);
    return m;
  };

  switch (node.shape_3d) {
    case 'mound': {
      const geo = new THREE.SphereGeometry(r, 32, 20, 0, Math.PI * 2, 0, Math.PI * 0.54);
      geo.scale(1, Math.max(0.35, h / r), 1);
      addMesh(geo, 0.02);
      break;
    }
    case 'bowl_liquid': {
      // Ceramic katori/bowl rim + liquid interior
      const bowlMat = new THREE.MeshStandardMaterial({
        color: 0xd7cfc4,
        roughness: 0.4,
        metalness: 0.25,
        side: THREE.DoubleSide,
        clippingPlanes: clippingPlane ? [clippingPlane] : [],
      });
      const bowlGeo = new THREE.CylinderGeometry(r * 1.06, r * 0.78, h * 1.05, 32, 1, true);
      addMesh(bowlGeo, h * 0.52, 0, 0, bowlMat);
      const bottomGeo = new THREE.CircleGeometry(r * 0.78, 32);
      bottomGeo.rotateX(-Math.PI / 2);
      addMesh(bottomGeo, 0.02, 0, 0, bowlMat);
      const liqGeo = new THREE.CylinderGeometry(r * 0.98, r * 0.75, h * 0.85, 32);
      addMesh(liqGeo, h * 0.44);
      break;
    }
    case 'cubes_in_gravy': {
      const offsets = [
        [-0.38, 0.25, -0.2], [0.35, 0.28, -0.25], [0.0, 0.32, 0.28],
        [-0.25, 0.24, 0.35], [0.32, 0.26, 0.25], [0.05, 0.3, -0.32],
      ];
      const cubeSize = Math.max(0.2, r * 0.32);
      offsets.forEach(([ox, oy, oz], i) => {
        const g = new THREE.BoxGeometry(cubeSize, cubeSize * 0.82, cubeSize);
        const m = addMesh(g, h * 0.5 + oy * 0.25, ox * r * 1.1, oz * r * 1.1);
        m.rotation.set(i * 0.2, i * 0.5, i * 0.15);
      });
      break;
    }
    case 'burger_bun_pair': {
      // Heel bun (bottom) + Crown dome (top)
      const heel = new THREE.CylinderGeometry(r, r * 0.95, h * 0.28, 32);
      addMesh(heel, h * 0.14);
      const crown = new THREE.SphereGeometry(r, 32, 20, 0, Math.PI * 2, 0, Math.PI * 0.5);
      crown.scale(1, 0.52, 1);
      addMesh(crown, h * 1.55);
      break;
    }
    case 'cylinder_layer':
    case 'flat_disc':
    case 'disc_layer':
    case 'sauce_layer':
    case 'surface_sheen': {
      const geo = new THREE.CylinderGeometry(r, r * 0.98, Math.max(0.06, h), 36);
      addMesh(geo, h * 0.5);
      break;
    }
    case 'square_slice_layer': {
      const side = r * 1.6;
      const geo = new THREE.BoxGeometry(side, Math.max(0.08, h), side);
      const m = addMesh(geo, h * 0.5);
      m.rotation.y = Math.PI / 8;
      break;
    }
    case 'rolled_cone': {
      const geo = new THREE.CylinderGeometry(r * 0.22, r * 0.42, r * 1.85, 28);
      geo.rotateZ(Math.PI / 2);
      addMesh(geo, h * 0.55);
      break;
    }
    case 'cake_wedge_base':
    case 'cake_wedge_frosting': {
      const shape = new THREE.Shape();
      shape.moveTo(0, 0);
      shape.lineTo(r * 1.5, -r * 0.55);
      shape.quadraticCurveTo(r * 1.65, 0, r * 1.5, r * 0.55);
      shape.closePath();
      const geo = new THREE.ExtrudeGeometry(shape, { depth: h, bevelEnabled: false });
      geo.rotateX(-Math.PI / 2);
      geo.translate(-r * 0.7, 0, 0);
      addMesh(geo, 0);
      break;
    }
    case 'chunks_embedded': {
      const pts = [[-0.4, 0.2, 0.1], [0.35, 0.25, -0.2], [0.05, 0.35, 0.3], [-0.2, 0.28, -0.35]];
      pts.forEach(([ox, oy, oz]) => {
        const g = new THREE.DodecahedronGeometry(r * 0.32, 1);
        addMesh(g, oy + 0.15, ox * r, oz * r);
      });
      break;
    }
    default: {
      // garnish_scatter / illustrative_emulsion
      const geo = new THREE.TorusGeometry(r * 0.65, Math.max(0.05, h * 0.35), 14, 32);
      geo.rotateX(Math.PI / 2);
      addMesh(geo, h * 0.5);
      break;
    }
  }

  // Subtle epistemic indicator ring for illustrative / inferred dissolved constituents
  if (isIllustrative) {
    const ringGeo = new THREE.RingGeometry(r * 0.96, r * 1.03, 40);
    ringGeo.rotateX(-Math.PI / 2);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0xd99b26,
      transparent: true,
      opacity: 0.75,
      side: THREE.DoubleSide,
    });
    const ring = new THREE.Mesh(ringGeo, ringMat);
    ring.position.y = 0.04;
    group.add(ring);
  }

  return group;
}

export const SpatialFoodStage3D: React.FC<Props> = ({
  nodes,
  geometryMode,
  plateDiameterCm,
  selectedNodeId,
  onSelectNode,
  spatialWireframe = false,
  darkMode = false,
}) => {
  const mountRef = useRef<HTMLDivElement | null>(null);
  const [explodeAmount, setExplodeAmount] = useState<number>(geometryMode === 'layered_exploded' ? 35 : 0);
  const [crossSectionEnabled, setCrossSectionEnabled] = useState<boolean>(false);
  const [sliceOffset, setSliceOffset] = useState<number>(0);
  const [autoRotate, setAutoRotate] = useState<boolean>(true);
  const [webglError, setWebglError] = useState<string | null>(null);

  const explodeRef = useRef(explodeAmount);
  const sliceRef = useRef({ enabled: crossSectionEnabled, offset: sliceOffset });
  const autoRotateRef = useRef(autoRotate);
  const selectedRef = useRef(selectedNodeId);
  const cameraAnglesRef = useRef({ theta: 0.65, phi: 0.92, radius: 6.8 });

  useEffect(() => { explodeRef.current = explodeAmount; }, [explodeAmount]);
  useEffect(() => { sliceRef.current = { enabled: crossSectionEnabled, offset: sliceOffset }; }, [crossSectionEnabled, sliceOffset]);
  useEffect(() => { autoRotateRef.current = autoRotate; }, [autoRotate]);
  useEffect(() => { selectedRef.current = selectedNodeId; }, [selectedNodeId]);

  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    let renderer: THREE.WebGLRenderer;
    try {
      renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    } catch {
      setWebglError('WebGL unavailable on this browser — switch to Interactive 2D mode.');
      return;
    }

    const width = container.clientWidth || 640;
    const height = container.clientHeight || 420;
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.localClippingEnabled = true;

    container.innerHTML = '';
    container.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(darkMode ? 0x181512 : 0xf6efe6);

    const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 100);

    // Culinary studio lighting
    const hemi = new THREE.HemisphereLight(0xfff9f0, darkMode ? 0x26201a : 0xd8cbb8, 0.95);
    scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xfff4e2, 1.35);
    keyLight.position.set(5, 8.5, 5.5);
    keyLight.castShadow = true;
    keyLight.shadow.mapSize.width = 1024;
    keyLight.shadow.mapSize.height = 1024;
    scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0xc2d8c0, 0.55);
    rimLight.position.set(-6, 4, -5);
    scene.add(rimLight);

    const clipPlane = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 10);

    // Calibrated Ceramic Plate & Measurement Grid
    const plateRadius = Math.max(2.2, (plateDiameterCm * 0.22) / 2);
    const plateGeo = new THREE.CylinderGeometry(plateRadius, plateRadius * 0.88, 0.14, 64);
    const plateMat = new THREE.MeshStandardMaterial({
      color: darkMode ? 0x2c2723 : 0xfbf8f3,
      roughness: 0.35,
      metalness: 0.06,
    });
    const plateMesh = new THREE.Mesh(plateGeo, plateMat);
    plateMesh.position.y = -0.07;
    plateMesh.receiveShadow = true;
    scene.add(plateMesh);

    const rimRing = new THREE.Mesh(
      new THREE.RingGeometry(plateRadius * 0.97, plateRadius * 1.0, 64),
      new THREE.MeshBasicMaterial({ color: 0xc85a32, side: THREE.DoubleSide, transparent: true, opacity: 0.45 })
    );
    rimRing.rotation.x = -Math.PI / 2;
    rimRing.position.y = 0.01;
    scene.add(rimRing);

    if (spatialWireframe) {
      const grid = new THREE.GridHelper(plateRadius * 2.6, 14, 0xc85a32, darkMode ? 0x3b352f : 0xd5c8b5);
      grid.position.y = -0.15;
      scene.add(grid);
    }

    // Build food component groups
    const nodeGroups: { group: THREE.Group; basePos: THREE.Vector3; node: SpatialNode }[] = [];
    nodes.forEach((node) => {
      const grp = buildNodeMesh(node, clipPlane, spatialWireframe);
      const basePos = new THREE.Vector3(node.position_3d[0], node.position_3d[1], node.position_3d[2]);
      grp.position.copy(basePos);
      scene.add(grp);
      nodeGroups.push({ group: grp, basePos, node });
    });

    // Pointer Orbit + Click Raycasting
    const raycaster = new THREE.Raycaster();
    const pointer = new THREE.Vector2();
    let dragging = false;
    let moved = false;
    let lastX = 0;
    let lastY = 0;

    const onPointerDown = (e: PointerEvent) => {
      dragging = true;
      moved = false;
      lastX = e.clientX;
      lastY = e.clientY;
      autoRotateRef.current = false;
      setAutoRotate(false);
    };

    const onPointerMove = (e: PointerEvent) => {
      if (!dragging) return;
      const dx = e.clientX - lastX;
      const dy = e.clientY - lastY;
      if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
      lastX = e.clientX;
      lastY = e.clientY;
      cameraAnglesRef.current.theta -= dx * 0.008;
      cameraAnglesRef.current.phi = Math.max(0.2, Math.min(1.42, cameraAnglesRef.current.phi - dy * 0.008));
    };

    const onPointerUp = (e: PointerEvent) => {
      dragging = false;
      if (!moved) {
        const rect = renderer.domElement.getBoundingClientRect();
        pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
        raycaster.setFromCamera(pointer, camera);
        const hits = raycaster.intersectObjects(nodeGroups.map((n) => n.group), true);
        if (hits.length > 0) {
          const hitId = hits[0].object.userData?.nodeId as string | undefined;
          onSelectNode(hitId || null);
        } else {
          onSelectNode(null);
        }
      }
    };

    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      cameraAnglesRef.current.radius = Math.max(3.6, Math.min(11.5, cameraAnglesRef.current.radius + e.deltaY * 0.005));
    };

    const dom = renderer.domElement;
    dom.addEventListener('pointerdown', onPointerDown);
    window.addEventListener('pointermove', onPointerMove);
    window.addEventListener('pointerup', onPointerUp);
    dom.addEventListener('wheel', onWheel, { passive: false });

    const onResize = () => {
      if (!container) return;
      const nw = container.clientWidth || 640;
      const nh = container.clientHeight || 420;
      camera.aspect = nw / nh;
      camera.updateProjectionMatrix();
      renderer.setSize(nw, nh);
    };
    window.addEventListener('resize', onResize);

    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let rafId = 0;

    const animate = () => {
      rafId = requestAnimationFrame(animate);
      if (autoRotateRef.current && !prefersReducedMotion) {
        cameraAnglesRef.current.theta += 0.0035;
      }

      const { theta, phi, radius } = cameraAnglesRef.current;
      camera.position.set(
        radius * Math.sin(phi) * Math.sin(theta),
        radius * Math.cos(phi) + 0.6,
        radius * Math.sin(phi) * Math.cos(theta)
      );
      camera.lookAt(0, 0.55, 0);

      // Update cross-section clipping plane
      clipPlane.constant = sliceRef.current.enabled ? sliceRef.current.offset : 12.0;

      // Update exploded view & selection emphasis
      const exp = explodeRef.current / 100;
      nodeGroups.forEach(({ group, basePos, node }) => {
        const isLayered = geometryMode === 'layered_exploded';
        const targetY = basePos.y + (isLayered ? node.layer_order * exp * 0.72 : exp * 0.35 * (node.layer_order + 0.2));
        const radialScale = isLayered ? 1.0 : 1.0 + exp * 0.42;
        group.position.x += (basePos.x * radialScale - group.position.x) * 0.14;
        group.position.y += (targetY - group.position.y) * 0.14;
        group.position.z += (basePos.z * radialScale - group.position.z) * 0.14;

        const isSelected = selectedRef.current === node.node_id;
        const targetScale = isSelected ? 1.07 : 1.0;
        group.scale.lerp(new THREE.Vector3(targetScale, targetScale, targetScale), 0.16);
      });

      renderer.render(scene, camera);
    };
    animate();

    return () => {
      cancelAnimationFrame(rafId);
      dom.removeEventListener('pointerdown', onPointerDown);
      window.removeEventListener('pointermove', onPointerMove);
      window.removeEventListener('pointerup', onPointerUp);
      dom.removeEventListener('wheel', onWheel);
      window.removeEventListener('resize', onResize);
      renderer.dispose();
    };
  }, [nodes, geometryMode, plateDiameterCm, spatialWireframe, darkMode, onSelectNode]);

  if (webglError) {
    return (
      <div className="p-8 text-center piatto-subtle rounded-xl">
        <p className="text-sm font-medium">{webglError}</p>
      </div>
    );
  }

  return (
    <div className="relative rounded-xl overflow-hidden border border-[var(--border-soft)]">
      <div ref={mountRef} className="w-full h-[380px] sm:h-[430px] cursor-grab active:cursor-grabbing" aria-label="Interactive 3D Food Digital Twin Canvas" />

      {/* Top HUD: Epistemic Legend & Plate Calibration */}
      <div className="absolute top-3 left-3 flex flex-wrap gap-1.5 pointer-events-none">
        <span className="px-2.5 py-1 rounded-full text-[11px] font-medium bg-[var(--bg-surface)]/90 border border-[var(--border-soft)] backdrop-blur-sm">
          Plate Ref: {plateDiameterCm} cm
        </span>
        <span className="px-2.5 py-1 rounded-full text-[11px] font-medium bg-[var(--bg-surface)]/90 border border-[var(--border-soft)] flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full bg-[#4A5D3F]" /> Observed / Estimated Solid
        </span>
        <span className="px-2.5 py-1 rounded-full text-[11px] font-medium bg-[var(--bg-surface)]/90 border border-[var(--border-soft)] flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full border border-[#D99B26] bg-[#D99B26]/40" /> Illustrative / Inferred Gravy
        </span>
      </div>

      {/* Bottom Interactive Spatial Controls */}
      <div className="p-3 bg-[var(--bg-surface)] border-t border-[var(--border-soft)] flex flex-wrap items-center justify-between gap-3 text-xs">
        <div className="flex items-center gap-2 min-w-[190px]">
          <Layers className="w-3.5 h-3.5 text-[var(--accent-terracotta)]" />
          <label htmlFor="explode-slider" className="font-medium whitespace-nowrap">Exploded View</label>
          <input
            id="explode-slider"
            type="range"
            min={0}
            max={100}
            value={explodeAmount}
            onChange={(e) => setExplodeAmount(Number(e.target.value))}
            className="w-24"
          />
          <span className="font-mono-sci w-8 text-right">{explodeAmount}%</span>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => setCrossSectionEnabled((v) => !v)}
            className={`px-2.5 py-1 rounded-md border flex items-center gap-1 font-medium transition ${
              crossSectionEnabled
                ? 'bg-[var(--accent-terracotta)] text-white border-[var(--accent-terracotta)]'
                : 'border-[var(--border-soft)] hover:bg-[var(--bg-subtle)]'
            }`}
          >
            <Scissors className="w-3.5 h-3.5" />
            Cross-Section
          </button>
          {crossSectionEnabled && (
            <input
              aria-label="Cross-section slice depth"
              type="range"
              min={-2.5}
              max={2.5}
              step={0.1}
              value={sliceOffset}
              onChange={(e) => setSliceOffset(Number(e.target.value))}
              className="w-20"
            />
          )}
        </div>

        <div className="flex items-center gap-1.5">
          <button
            type="button"
            onClick={() => setAutoRotate((v) => !v)}
            className="px-2.5 py-1 rounded-md border border-[var(--border-soft)] hover:bg-[var(--bg-subtle)] flex items-center gap-1"
          >
            <Sparkles className="w-3.5 h-3.5" /> {autoRotate ? 'Pause Orbit' : 'Auto Orbit'}
          </button>
          <button
            type="button"
            onClick={() => {
              cameraAnglesRef.current = { theta: 0.65, phi: 0.92, radius: 6.8 };
              setExplodeAmount(0);
              setCrossSectionEnabled(false);
            }}
            className="px-2.5 py-1 rounded-md border border-[var(--border-soft)] hover:bg-[var(--bg-subtle)] flex items-center gap-1"
          >
            <RotateCcw className="w-3.5 h-3.5" /> Reset
          </button>
        </div>
      </div>
      <div className="px-3 py-1.5 bg-[var(--bg-subtle)] text-[11px] text-[var(--text-secondary)] flex items-center gap-1.5">
        <Eye className="w-3.5 h-3.5 shrink-0" />
        Drag to orbit, scroll to zoom, and click any 3D component to inspect its volume, density, provenance, and nutrition.
      </div>
    </div>
  );
};
