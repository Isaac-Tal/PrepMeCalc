// Letters as solid blocks, and a small typesetter that lays out fractions, powers and roots.
import { THREE } from '../stage.js';
import GLYPHS from 'virtual:glyphs';

const DEPTH = 0.2;
const geos = {};

export function glyphGeo(ch) {
  if (geos[ch]) return geos[ch];
  const path = new THREE.ShapePath();
  for (const [t, ...v] of GLYPHS[ch].d) {
    if (t === 'M') path.moveTo(...v);
    else if (t === 'L') path.lineTo(...v);
    else if (t === 'Q') path.quadraticCurveTo(...v);
    else if (t === 'C') path.bezierCurveTo(...v);
  }
  const g = new THREE.ExtrudeGeometry(path.toShapes(true), { depth: DEPTH, bevelEnabled: true, bevelThickness: 0.018, bevelSize: 0.012, bevelSegments: 2, curveSegments: 6 });
  g.translate(-GLYPHS[ch].w / 2, 0, -DEPTH / 2);
  return (geos[ch] = g);
}
export function barGeo() {
  return (geos.bar ??= new THREE.BoxGeometry(1, 1, DEPTH));
}
export function radGeo() {
  if (geos.rad) return geos.rad;
  // The tick of a root sign, one unit tall. The roof is a separate bar.
  const s = new THREE.Shape([[0, 0.42], [0.13, 0.5], [0.25, 0.2], [0.47, 1], [0.55, 1], [0.55, 0.95], [0.27, 0], [0.2, 0], [0.09, 0.37], [0.02, 0.36]].map((p) => new THREE.Vector2(...p)));
  return (geos.rad = new THREE.ExtrudeGeometry(s, { depth: DEPTH, bevelEnabled: false }).translate(-0.55, 0, -DEPTH / 2));
}

const AXIS = 0.27; // height of the minus sign, where fraction bars sit
const BAR = 0.05;

// Expression parts: a string of letters, {sup}, {frac:[top,bottom]}, {root}, {br:1}
function row(parts, k) {
  let x = 0, up = 0.7 * k, down = -0.22 * k;
  const out = [];
  const add = (box, dx, dy) => {
    for (const p of box.out) out.push({ ...p, x: p.x + dx, y: p.y + dy });
    up = Math.max(up, box.up + dy);
    down = Math.min(down, box.down + dy);
  };
  for (const part of parts) {
    if (typeof part === 'string') {
      for (const ch of part) {
        if (ch === ' ') { x += 0.2 * k; continue; }
        const w = GLYPHS[ch].w * k, pad = '+−=±'.includes(ch) ? 0.17 * k : 0.012 * k;
        x += pad;
        out.push({ t: ch, x: x + w / 2, y: 0, sx: k, sy: k });
        x += w + pad;
      }
    } else if (part.sup) {
      const b = row([part.sup], k * 0.62);
      add(b, x + 0.03 * k, (part.h ?? 0.42) * k);
      x += b.w + 0.05 * k;
    } else if (part.frac) {
      const a = row(part.frac[0], k * 0.8), b = row(part.frac[1], k * 0.8), w = Math.max(a.w, b.w) + 0.16 * k, y = AXIS * k;
      out.push({ t: 'bar', x: x + w / 2 + 0.04 * k, y, sx: w, sy: BAR * k });
      add(a, x + 0.04 * k + (w - a.w) / 2, y + 0.13 * k - a.down);
      add(b, x + 0.04 * k + (w - b.w) / 2, y - 0.13 * k - b.up);
      x += w + 0.08 * k;
    } else if (part.root) {
      const b = row(part.root, k), h = b.up - b.down + 0.1 * k, tick = 0.55 * h;
      out.push({ t: 'rad', x: x + tick, y: b.down - 0.02 * k, sx: h, sy: h });
      out.push({ t: 'bar', x: x + tick + (b.w + 0.06 * k) / 2 - 0.02 * k, y: b.down - 0.02 * k + h * 0.975, sx: b.w + 0.1 * k, sy: h * 0.05 });
      add(b, x + tick + 0.04 * k, 0);
      x += tick + b.w + 0.08 * k;
    }
  }
  return { out, w: x, up, down };
}

// Lays out an expression centred on 0,0. A {br} starts a new line.
export function typeset(parts) {
  const lines = [[]];
  for (const p of parts) p.br ? lines.push([]) : lines.at(-1).push(p);
  const boxes = lines.map((l) => row(l, 1)), gap = 0.35;
  const w = Math.max(...boxes.map((b) => b.w)), h = boxes.reduce((s, b) => s + b.up - b.down, 0) + gap * (boxes.length - 1);
  let top = h / 2;
  const out = [];
  for (const b of boxes) {
    for (const p of b.out) out.push({ ...p, x: p.x - b.w / 2, y: p.y + top - b.up });
    top -= b.up - b.down + gap;
  }
  return { out, w, h };
}
