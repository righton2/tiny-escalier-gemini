import React from 'react';

export interface SvgPolyItem {
  type: 'poly';
  pts: [number, number][];
  fc: string;
  ec: string;
  lw: number;
  alpha: number;
  hatch: string;
  ls: string;
}

export interface SvgCircleItem {
  type: 'circle';
  cx: number;
  cy: number;
  r: number;
  fc: string;
  ec: string;
  lw: number;
  alpha: number;
}

export interface SvgPathItem {
  type: 'path';
  vertices: [number, number][];
  codes: number[];
  fc: string;
  ec: string;
  lw: number;
  alpha: number;
  hatch: string;
}

export interface SvgLineItem {
  type: 'line';
  pts: [number, number][];
  ec: string;
  lw: number;
  dashed: boolean;
}

export interface SvgMarkersItem {
  type: 'markers';
  pts: [number, number][];
  fc: string;
  ec: string;
  r: number;
}

export type SvgItem =
  | SvgPolyItem
  | SvgCircleItem
  | SvgPathItem
  | SvgLineItem
  | SvgMarkersItem;

export interface SceneViewData {
  xlim: [number, number];
  ylim: [number, number];
  items: SvgItem[];
  labels: { text: string; x: number; y: number }[];
}

export interface LivePlanData {
  version: string;
  gardeCorps: {
    type: string;
    optionRetenue: string;
    ropeDiamMm: number;
    stepY: number;
    roofY: number;
    brins: number;
    pitons: number;
    pitonsM5: number;
    pitonsM4: number;
    pitonsToit: number;
    lenNetM: number;
    hMin: number;
    hMax: number;
    hMaxM4: number;
    pasMaxMm: number;
  };
  iso: {
    SE: SceneViewData;
    NE: SceneViewData;
  };
  ortho: {
    SUD: SceneViewData;
    EST: SceneViewData;
    NORD: SceneViewData;
  };
  c17: {
    hMin: number;
    hMax: number;
    hMaxM4: number;
    zTopRight: number;
    zm5: number;
    zm4: number;
    v3: { x0: number; x1: number; z0: number; z1: number };
    boxesXZ: { id: string; x0: number; x1: number; z0: number; z1: number }[];
    roofXZ: [number, number][];
    ropeXZ: [number, number][];
    ossatureYZ: { id: string; y0: number; y1: number; z0: number; z1: number }[];
    fenetresYZ: { id: string; y0: number; y1: number; z0: number; z1: number }[];
    stepsYZ: { id: string; y0: number; y1: number; z0: number; z1: number }[];
    ropeYZ: [number, number][];
    decroche: { y: number; z_mur: number; z_plat: number };
    handrail: { x: number; y: [number, number]; z: [number, number] };
    anchors: { id: string; pos: string; phase: string; note: string }[];
  };
}

interface LivePlanViewProps {
  chapterRef: string;
  chapterTitle: string;
  docId: string;
  pageNumber: number;
  pageCount: number;
  data: LivePlanData;
}

function buildSvgPath(vertices: [number, number][], codes: number[]): string {
  const parts: string[] = [];
  for (let i = 0; i < vertices.length; i++) {
    const [x, y] = vertices[i];
    const code = codes[i];
    if (code === 1) {
      parts.push(`M ${x} ${-y}`);
    } else if (code === 79) {
      parts.push('Z');
    } else {
      parts.push(`L ${x} ${-y}`);
    }
  }
  return parts.join(' ');
}

function SceneRenderer({
  scene,
  scaleLw,
  title,
  subtitle,
}: {
  scene: SceneViewData;
  scaleLw: number;
  title: string;
  subtitle: string;
}) {
  const [x0, x1] = scene.xlim;
  const [y0, y1] = scene.ylim;
  const w = x1 - x0;
  const h = y1 - y0;
  const padX = w * 0.04;
  const padY = h * 0.04;
  const vx = x0 - padX;
  const vy = -y1 - padY;
  const vw = w + 2 * padX;
  const vh = h + 2 * padY;

  const fontSize = Math.max(22, Math.min(46, vw * 0.017));

  return (
    <div className="flex h-full flex-col">
      <div className="mb-1.5 flex flex-wrap items-baseline justify-between gap-2 px-1">
        <div>
          <h2 className="text-[13px] font-bold text-[#111] sm:text-sm">{title}</h2>
          <p className="text-[11px] text-[#555]">{subtitle}</p>
        </div>
        <div className="flex flex-wrap items-center gap-2 text-[10px] font-medium text-[#444]">
          <span className="inline-flex items-center gap-1">
            <span className="inline-block h-2.5 w-2.5 border border-[#a55a00] bg-[#f28c28]/55" />
            Ossature
          </span>
          <span className="inline-flex items-center gap-1">
            <span className="inline-block h-2.5 w-2.5 border border-[#3b8aa3] bg-[#9ed9ea]/70" />
            Fenêtres
          </span>
          <span className="inline-flex items-center gap-1">
            <span className="inline-block h-0.5 w-4 bg-[#2a6f97]" />
            Corde tissée en V (M4+M5 · 14 brins)
          </span>
          <span className="inline-flex items-center gap-1">
            <span className="inline-block h-0.5 w-4 border-t-2 border-dashed border-[#8a6d3b]" />
            Décroché toit Y 850
          </span>
        </div>
      </div>

      <div className="relative flex-1 overflow-hidden rounded border border-[#d6d3c9] bg-[#fcfbf8]">
        <svg
          viewBox={`${vx} ${vy} ${vw} ${vh}`}
          className="block h-full w-full"
          preserveAspectRatio="xMidYMid meet"
        >
          <defs>
            <pattern id="hatch-diag" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1="0" y1="0" x2="0" y2="28" stroke="#666" strokeWidth="1.8" strokeOpacity="0.35" />
            </pattern>
            <pattern id="hatch-back" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
              <line x1="0" y1="0" x2="0" y2="28" stroke="#555" strokeWidth="1.6" strokeOpacity="0.35" />
            </pattern>
          </defs>

          {scene.items.map((it, idx) => {
            if (it.type === 'poly') {
              const pts = it.pts.map(([px, py]) => `${px},${-py}`).join(' ');
              const fill = it.fc === 'none' ? 'none' : it.fc;
              const stroke = it.ec === 'none' ? 'none' : it.ec;
              return (
                <g key={idx}>
                  <polygon
                    points={pts}
                    fill={fill}
                    fillOpacity={it.alpha}
                    stroke={stroke}
                    strokeWidth={it.lw * scaleLw}
                    strokeLinejoin="round"
                  />
                  {it.hatch && (
                    <polygon
                      points={pts}
                      fill={it.hatch.includes('\\') ? 'url(#hatch-back)' : 'url(#hatch-diag)'}
                      stroke="none"
                      pointerEvents="none"
                    />
                  )}
                </g>
              );
            }
            if (it.type === 'path') {
              const d = buildSvgPath(it.vertices, it.codes);
              return (
                <path
                  key={idx}
                  d={d}
                  fill={it.fc === 'none' ? 'none' : it.fc}
                  fillOpacity={it.alpha}
                  fillRule="evenodd"
                  stroke={it.ec === 'none' ? 'none' : it.ec}
                  strokeWidth={it.lw * scaleLw}
                  strokeLinejoin="round"
                />
              );
            }
            if (it.type === 'circle') {
              return (
                <circle
                  key={idx}
                  cx={it.cx}
                  cy={-it.cy}
                  r={it.r}
                  fill={it.fc === 'none' ? 'none' : it.fc}
                  fillOpacity={it.alpha}
                  stroke={it.ec === 'none' ? 'none' : it.ec}
                  strokeWidth={it.lw * scaleLw}
                />
              );
            }
            if (it.type === 'line') {
              const pts = it.pts.map(([px, py]) => `${px},${-py}`).join(' ');
              return (
                <polyline
                  key={idx}
                  points={pts}
                  fill="none"
                  stroke={it.ec}
                  strokeWidth={Math.max(it.lw * scaleLw, it.ec === '#2a6f97' || it.ec === '#2c5e7a' ? scaleLw * 1.45 : it.lw * scaleLw)}
                  strokeDasharray={it.dashed ? `${scaleLw * 5} ${scaleLw * 2.8}` : undefined}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              );
            }
            if (it.type === 'markers') {
              return (
                <g key={idx}>
                  {it.pts.map(([px, py], mIdx) => (
                    <circle
                      key={mIdx}
                      cx={px}
                      cy={-py}
                      r={Math.max(it.r * scaleLw * 0.72, scaleLw * 1.4)}
                      fill={it.fc}
                      stroke={it.ec}
                      strokeWidth={scaleLw * 0.5}
                    />
                  ))}
                </g>
              );
            }
            return null;
          })}

          {/* Crisp non-overlapping identification labels */}
          {scene.labels.map((lbl) => (
            <text
              key={lbl.text}
              x={lbl.x}
              y={-lbl.y}
              fontSize={fontSize}
              fontWeight="700"
              textAnchor="middle"
              dominantBaseline="middle"
              fill="#111110"
              stroke="#ffffff"
              strokeWidth={fontSize * 0.24}
              paintOrder="stroke"
            >
              {lbl.text}
            </text>
          ))}
        </svg>
      </div>
    </div>
  );
}

function C17Sheet({
  c17,
  gc,
}: {
  c17: LivePlanData['c17'];
  gc: LivePlanData['gardeCorps'];
}) {
  const xTicks1 = [0, 200, 400, 600, 800];
  const zTicks = [0, 500, 1000, 1500, 2000, 2500];
  const yTicks2 = [-250, 0, 250, 500, 750, 1000];

  const colBox: Record<string, string> = {
    M4: '#b4b4b4',
    M5: '#9c9c9c',
    J5: '#d6d6d6',
    Tv3: '#a6a6a6',
  };

  return (
    <div className="flex h-full flex-col gap-2">
      {/* Sub-banner */}
      <div className="rounded border border-[#dcd9cf] bg-[#fbf8ec] px-3 py-1.5 text-[11px] text-[#333]">
        <span className="font-bold text-[#111]">Option B M4 + M5 validée (GC-P supprimé) :</span> 1 corde continue Ø{gc.ropeDiamMm} mm{' '}
        <strong>tissée de haut en bas en V d&apos;un seul tenant</strong> ({gc.brins} brins, {gc.pitons} pitons = {gc.pitonsM5} M5 + {gc.pitonsM4} M4 + {gc.pitonsToit} toit, pas ≤ {gc.pasMaxMm} mm,{' '}
        <strong>~{gc.lenNetM} m nets / acheter 19–20 m</strong>) + main courante volée 2 montante (+50°, TR1 / V1).
      </div>

      {/* Double Vue 1 & Vue 2 */}
      <div className="grid flex-1 grid-cols-1 gap-3 lg:grid-cols-2">
        {/* Vue 1 : X-Z */}
        <div className="flex flex-col rounded border border-[#d6d3c9] bg-[#fcfbf8] p-2">
          <div className="mb-1 text-center text-[11.5px] font-bold text-[#111]">
            Vue sud côté salon : corde continue tissée en V M5 + M4 → toit (Y 850)
          </div>
          <svg viewBox="-120 -2690 980 2820" className="w-full flex-1" preserveAspectRatio="xMidYMid meet">
            <defs>
              <pattern id="c17-hatch" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                <line x1="0" y1="0" x2="0" y2="24" stroke="#333" strokeWidth="1.6" strokeOpacity="0.45" />
              </pattern>
            </defs>

            {/* Grid */}
            {xTicks1.map((x) => (
              <g key={`gx-${x}`}>
                <line x1={x} y1={-2620} x2={x} y2={0} stroke="#e3e1da" strokeWidth="1.5" />
                <text x={x} y={42} fontSize="24" textAnchor="middle" fill="#555">
                  {x}
                </text>
              </g>
            ))}
            {zTicks.map((z) => (
              <g key={`gz1-${z}`}>
                <line x1={-60} y1={-z} x2={820} y2={-z} stroke="#e3e1da" strokeWidth="1.5" />
                <text x={-72} y={-z + 8} fontSize="23" textAnchor="end" fill="#555">
                  {z}
                </text>
              </g>
            ))}
            <line x1={-80} y1={0} x2={820} y2={0} stroke="#222" strokeWidth="3.2" />

            {/* Wall V3 */}
            <rect
              x={c17.v3.x0}
              y={-c17.v3.z1}
              width={c17.v3.x1 - c17.v3.x0}
              height={c17.v3.z1 - c17.v3.z0}
              fill="#f28c28"
              fillOpacity={0.55}
              stroke="#a55a00"
              strokeWidth="2"
            />
            <text x={-18} y={-600} fontSize="22" textAnchor="middle" fill="#6d3a00" transform="rotate(-90 -18 -600)">
              V3 (Y 838–873)
            </text>

            {/* Escalier M4, M5, J5, Tv3 */}
            {['J5', 'Tv3', 'M4', 'M5'].map((k) => {
              const b = c17.boxesXZ.find((it) => it.id === k);
              if (!b) return null;
              return (
                <g key={k}>
                  <rect
                    x={b.x0}
                    y={-b.z1}
                    width={b.x1 - b.x0}
                    height={b.z1 - b.z0}
                    fill={colBox[k] ?? '#ccc'}
                    stroke="#222"
                    strokeWidth="2.4"
                  />
                  {k === 'Tv3' && (
                    <rect
                      x={b.x0}
                      y={-b.z1}
                      width={b.x1 - b.x0}
                      height={b.z1 - b.z0}
                      fill="url(#c17-hatch)"
                    />
                  )}
                  <text
                    x={(b.x0 + b.x1) / 2}
                    y={k === 'Tv3' ? -1020 : -(b.z0 + b.z1) / 2}
                    fontSize={k === 'M4' || k === 'M5' ? '26' : '22'}
                    fontWeight="700"
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill="#111"
                  >
                    {k}
                  </text>
                </g>
              );
            })}

            {/* Décroché toit 2 pentes Y 850 */}
            <polyline
              points={c17.roofXZ.map(([x, z]) => `${x},${-z}`).join(' ')}
              fill="none"
              stroke="#8a6d3b"
              strokeWidth="6"
            />
            <text x={410} y={-2580} fontSize="24" fontWeight="700" textAnchor="middle" fill="#6d4c1d">
              Décroché toit Y 850 (Z 2130 → 2540 à X 759)
            </text>

            {/* Corde continue tissée en V (M5 + M4 : 14 brins, Option B validée) */}
            <polyline
              points={c17.ropeXZ.map(([x, z]) => `${x},${-z}`).join(' ')}
              fill="none"
              stroke="#2a6f97"
              strokeWidth="6"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            {c17.ropeXZ.map(([x, z], idx) => (
              <circle
                key={`rp-${idx}`}
                cx={x}
                cy={-z}
                r="8.5"
                fill="#2a6f97"
                stroke="#ffffff"
                strokeWidth="2.5"
              />
            ))}

            {/* Label badge A-GC5 */}
            <rect x={155} y={-1745} width={330} height={85} rx="6" fill="#ffffff" fillOpacity={0.94} stroke="#2a6f97" strokeWidth="2.2" />
            <text x={320} y={-1712} fontSize="22" fontWeight="700" textAnchor="middle" fill="#1b4f62">
              Option B M4 + M5 validée (A-GC5)
            </text>
            <text x={320} y={-1678} fontSize="20" fontWeight="700" textAnchor="middle" fill="#1b4f62">
              Ø{gc.ropeDiamMm} · {gc.brins} brins · {gc.pitons} pitons · pas ≤ {gc.pasMaxMm}
            </text>

            {/* Cote H libre M5→M4 */}
            <line x1={640} y1={-c17.zm4} x2={765} y2={-c17.zm4} stroke="#777" strokeWidth="1.5" strokeDasharray="4 5" />
            <line x1={640} y1={-c17.zTopRight} x2={765} y2={-c17.zTopRight} stroke="#777" strokeWidth="1.5" strokeDasharray="4 5" />
            <line x1={745} y1={-c17.zm4} x2={745} y2={-c17.zTopRight} stroke="#333" strokeWidth="2.5" />
            <text
              x={772}
              y={-(c17.zm4 + c17.zTopRight) / 2}
              fontSize="22"
              fontWeight="700"
              textAnchor="middle"
              fill="#222"
              transform={`rotate(-90 772 ${-(c17.zm4 + c17.zTopRight) / 2})`}
            >
              {c17.hMin}–{c17.hMaxM4} mm (≥ 900)
            </text>
            <text x={350} y={-230} fontSize="20" textAnchor="middle" fill="#555">
              Fen-S débute à Y 873 (après décroché Y 850 : 0 gêne)
            </text>
            <text x={370} y={96} fontSize="23" textAnchor="middle" fill="#333">
              X (mm) : mur à gauche (0)
            </text>
          </svg>
        </div>

        {/* Vue 2 : Y-Z */}
        <div className="flex flex-col rounded border border-[#d6d3c9] bg-[#fcfbf8] p-2">
          <div className="mb-1 text-center text-[11.5px] font-bold text-[#111]">
            Élévation mur gauche (X = 0) : décroché Y 850, TR1 / V1
          </div>
          <svg viewBox="-370 -2860 1630 2990" className="w-full flex-1" preserveAspectRatio="xMidYMid meet">
            {yTicks2.map((y) => (
              <g key={`gy-${y}`}>
                <line x1={y} y1={-2775} x2={y} y2={0} stroke="#e3e1da" strokeWidth="2" />
                <text x={y} y={42} fontSize="34" textAnchor="middle" fill="#555">
                  {y}
                </text>
              </g>
            ))}
            {zTicks.map((z) => (
              <g key={`gz2-${z}`}>
                <line x1={-300} y1={-z} x2={1200} y2={-z} stroke="#e3e1da" strokeWidth="2" />
                <text x={-315} y={-z + 10} fontSize="32" textAnchor="end" fill="#555">
                  {z}
                </text>
              </g>
            ))}
            <line x1={-300} y1={0} x2={1200} y2={0} stroke="#222" strokeWidth="4.5" />
            <line x1={-300} y1={-2775} x2={850} y2={-2775} stroke="#777" strokeWidth="3" strokeDasharray="8 10" />
            <text x={-260} y={-2725} fontSize="26" fill="#555">
              Plafond mur Z 2775
            </text>

            {/* Ossature */}
            {c17.ossatureYZ.map((o) => (
              <rect
                key={o.id}
                x={o.y0}
                y={-o.z1}
                width={o.y1 - o.y0}
                height={o.z1 - o.z0}
                fill="#f28c28"
                fillOpacity={0.48}
                stroke="#a55a00"
                strokeWidth="2.2"
              />
            ))}
            <text x={417} y={-2660} fontSize="32" fontWeight="700" textAnchor="middle" fill="#6d3a00">
              V1
            </text>
            <text x={855} y={-1980} fontSize="32" fontWeight="700" textAnchor="middle" fill="#6d3a00">
              V3
            </text>
            <text x={675} y={-2065} fontSize="28" fontWeight="700" textAnchor="middle" fill="#6d3a00">
              TR1
            </text>
            <text x={120} y={-2020} fontSize="32" fontWeight="700" textAnchor="middle" fill="#6d3a00">
              R1
            </text>

            {/* Fenetres */}
            {c17.fenetresYZ.map((f) => {
              const y0 = Math.max(f.y0, -300);
              const y1 = Math.min(f.y1, 1200);
              if (y1 <= y0) return null;
              return (
                <g key={f.id}>
                  <rect
                    x={y0}
                    y={-f.z1}
                    width={y1 - y0}
                    height={f.z1 - f.z0}
                    fill="#9ed9ea"
                    fillOpacity={0.65}
                    stroke="#3b8aa3"
                    strokeWidth="2.6"
                  />
                  <text
                    x={(y0 + y1) / 2}
                    y={-(f.z0 + f.z1) / 2}
                    fontSize="34"
                    fontWeight="700"
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill="#1b4f62"
                  >
                    {f.id}
                  </text>
                </g>
              );
            })}

            {/* Marches M4-M8 + Mezzanine */}
            {c17.stepsYZ.map((s) => (
              <g key={s.id}>
                <rect
                  x={s.y0}
                  y={-s.z1}
                  width={s.y1 - s.y0}
                  height={s.z1 - s.z0}
                  fill="#b4b4b4"
                  stroke="#222"
                  strokeWidth="3"
                />
                <text x={(s.y0 + s.y1) / 2} y={-s.z1 - 24} fontSize="32" fontWeight="700" textAnchor="middle" fill="#111">
                  {s.id}
                </text>
              </g>
            ))}
            <rect x={-300} y={-2030} width={300} height={14} fill="#555" stroke="#222" strokeWidth="2.5" />
            <text x={-150} y={-2065} fontSize="30" textAnchor="middle" fill="#333">
              Mezz. Z 2030
            </text>

            {/* Décroché toit Y 850 + Corde tissée */}
            <line
              x1={c17.decroche.y}
              y1={-c17.decroche.z_mur}
              x2={c17.decroche.y}
              y2={-c17.decroche.z_plat}
              stroke="#8a6d3b"
              strokeWidth="7"
              strokeDasharray="18 10"
            />
            <polyline
              points={c17.ropeYZ.map(([y, z]) => `${y},${-z}`).join(' ')}
              fill="none"
              stroke="#2a6f97"
              strokeWidth="7"
              strokeLinejoin="round"
            />

            {/* Main courante volée 2 (parallèle à l'escalier : +50°, TR1 → V1 → M8) */}
            <line
              x1={c17.handrail.y[0]}
              y1={-c17.handrail.z[0]}
              x2={c17.handrail.y[1]}
              y2={-c17.handrail.z[1]}
              stroke="#1d2d44"
              strokeWidth="10"
              strokeLinecap="round"
            />
            <circle cx={568} cy={-2128} r="20" fill="#1a9641" stroke="#ffffff" strokeWidth="3.5" />
            <circle cx={417} cy={-2310} r="20" fill="#7b1fa2" stroke="#ffffff" strokeWidth="3.5" />

            <text x={895} y={-2420} fontSize="29" fontWeight="700" fill="#6d4c1d">
              Décroché Y 850 (Z 2130→2540)
            </text>
            <text x={665} y={-1610} fontSize="30" fontWeight="700" textAnchor="middle" fill="#1b4f62">
              A-GC5 corde tissée
            </text>
            <text x={625} y={-2245} fontSize="27" fontWeight="700" textAnchor="start" fill="#147533">
              A-GC3 (TR1)
            </text>
            <line x1={620} y1={-2232} x2={576} y2={-2142} stroke="#1a9641" strokeWidth="3" />
            <text x={285} y={-2260} fontSize="27" fontWeight="700" textAnchor="end" fill="#5e177c">
              A-GC4 (V1)
            </text>
            <line x1={295} y1={-2265} x2={402} y2={-2305} stroke="#7b1fa2" strokeWidth="3" />
            <text x={155} y={-2550} fontSize="27" fontWeight="700" textAnchor="end" fill="#1d2d44">
              Main courante volée 2 (+50°)
            </text>
            <text x={450} y={96} fontSize="34" textAnchor="middle" fill="#333">
              Y (mm) : mezzanine à gauche (0), salon à droite
            </text>
          </svg>
        </div>
      </div>

      {/* Tableau synthèse des ancrages */}
      <div className="overflow-hidden rounded border border-[#555] bg-[#f6f7f9] text-[11px]">
        <table className="w-full border-collapse">
          <tbody>
            {c17.anchors.map((a, idx) => (
              <tr key={a.id} className={idx > 0 ? 'border-t border-[#d8d8d2]' : ''}>
                <td className="px-2.5 py-1.5 font-bold text-[#1d2d44] whitespace-nowrap">{a.id}</td>
                <td className="px-2.5 py-1.5 text-[#222] whitespace-nowrap">{a.pos}</td>
                <td className="px-2.5 py-1.5 font-bold text-[#b01818] whitespace-nowrap">{a.phase}</td>
                <td className="px-2.5 py-1.5 text-[#444]">{a.note}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default function LivePlanView({
  chapterRef,
  chapterTitle,
  docId,
  pageNumber,
  pageCount,
  data,
}: LivePlanViewProps) {
  const { gardeCorps: gc } = data;

  let content: React.ReactNode = null;
  if (chapterRef === 'A:1.2') {
    content = (
      <SceneRenderer
        scene={data.iso.SE}
        scaleLw={6.2}
        title="Perspective depuis le sud-est (vue d'ensemble, côté salon)"
        subtitle={`Option B M4 + M5 validée : corde continue Ø${gc.ropeDiamMm} mm tissée en V (${gc.brins} brins, ${gc.pitons} pitons, ~${gc.lenNetM} m nets) ↔ décroché toit Y ${gc.roofY} · zéro poteau GC-P`}
      />
    );
  } else if (chapterRef === 'A:1.3') {
    content = (
      <SceneRenderer
        scene={data.iso.NE}
        scaleLw={6.2}
        title="Perspective depuis le nord-est (vue d'ensemble, côté cuisine)"
        subtitle={`Option B M4 + M5 validée : corde continue Ø${gc.ropeDiamMm} mm tissée en V ↔ décroché toit Y ${gc.roofY} + main courante volée 2 (+50°, TR1 → V1 → M8)`}
      />
    );
  } else if (chapterRef === 'A:1.4') {
    content = (
      <SceneRenderer
        scene={data.ortho.SUD}
        scaleLw={4.8}
        title="Vue SUD — depuis le salon (façade des marches et des caissons)"
        subtitle={`Option B M4 + M5 validée : tissage en V d'un seul tenant (pitons M5+M4 Y ${gc.stepY} ↔ toit Y ${gc.roofY}, entraxe ≤ ${gc.pasMaxMm} mm)`}
      />
    );
  } else if (chapterRef === 'A:1.5') {
    content = (
      <SceneRenderer
        scene={data.ortho.EST}
        scaleLw={4.5}
        title="Vue EST — depuis l'entrée (profil de la volée, mezzanine et mur)"
        subtitle={`Décroché toit à Y ${gc.roofY} (avant Fen-S à Y 873) + tissage corde M4+M5 + main courante volée 2`}
      />
    );
  } else if (chapterRef === 'A:1.6') {
    content = (
      <SceneRenderer
        scene={data.ortho.NORD}
        scaleLw={4.8}
        title="Vue NORD — depuis la cuisine"
        subtitle={`Tissage en V M4+M5 vu depuis la cuisine (${gc.brins} brins, zéro poteau GC-P)`}
      />
    );
  } else if (chapterRef === 'C:1.7') {
    content = <C17Sheet c17={data.c17} gc={gc} />;
  }

  return (
    <div className="flex flex-col overflow-hidden rounded-[2px] border border-[#b5b2a8] bg-white shadow-lg">
      {/* A4 Page Architectural Header */}
      <div className="bg-[#111110] px-4 py-2 text-white">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 min-w-0">
            <span className="rounded bg-[#b8964a] px-1.5 py-0.5 text-[10px] font-bold text-[#111110]">
              {chapterRef}
            </span>
            <h3 className="truncate text-xs font-bold tracking-wide sm:text-sm">{chapterTitle}</h3>
          </div>
          <span className="rounded border border-emerald-400/50 bg-emerald-500/20 px-2 py-0.5 text-[10px] font-semibold text-emerald-200">
            Vue à jour · modèle {data.version}
          </span>
        </div>
      </div>
      <div className="h-[2px] w-full bg-[#b8964a]" />

      {/* Body */}
      <div className="aspect-[1169/827] w-full overflow-hidden p-3 sm:p-4">
        {content}
      </div>

      {/* Footer */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-t border-[#e0ded6] bg-[#f8f7f3] px-4 py-1.5 text-[10px] text-[#555]">
        <span>
          Escalier Tiny - {docId} {data.version} - plan A850 - cotes en mm · géométrie directe depuis model.py
        </span>
        <span className="font-semibold tabular-nums">
          {docId} p. {pageNumber} / {pageCount}
        </span>
      </div>
    </div>
  );
}
