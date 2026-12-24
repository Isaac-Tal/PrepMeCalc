// A vase as an integral: curve, rectangles, discs, and the smooth limit.
import { THREE, solid, floor, glazed, matte, Strand, keys, span, lerp, ease, clamp } from '../stage.js';

const H = 6, SEG = 72, MAX = 48;
// Outline of the vase: radius at height y (0..1).
const radius = (v) => 0.86 + 0.98 * Math.exp(-(((v - 0.36) / 0.21) ** 2)) - 0.36 * Math.exp(-(((v - 0.8) / 0.1) ** 2)) + 0.3 * Math.exp(-(((v - 1.02) / 0.07) ** 2));
const exact = (() => { let s = 0; const n = 4000; for (let i = 0; i < n; i++) s += Math.PI * radius((i + 0.5) / n) ** 2 * (H / n); return s; })();

export default function advanced({ shade }) {
  const group = new THREE.Group(), glaze = glazed('#d3e4d6', { roughness: 0.34, side: THREE.DoubleSide }), brass = glazed('#e0a94a'), bone = matte('#efe8d8');
  // One mesh holds every disc: bottom, side, top and the two cut faces, rebuilt when the shape changes.
  const ring = SEG + 1, geo = new THREE.BufferGeometry(), per = ring * 6 + 8;
  const pos = new Float32Array(MAX * per * 3), nor = new Float32Array(MAX * per * 3), idx = [];
  for (let d = 0; d < MAX; d++) {
    const o = d * per;
    for (let j = 0; j < SEG; j++) {
      const q = (a, b) => idx.push(o + a + j, o + a + j + 1, o + b + j, o + b + j, o + a + j + 1, o + b + j + 1);
      q(0, ring); q(2 * ring, 3 * ring); q(4 * ring, 5 * ring);
    }
    const f = o + 6 * ring;
    idx.push(f, f + 1, f + 2, f + 2, f + 1, f + 3, f + 4, f + 6, f + 5, f + 6, f + 7, f + 5);
  }
  geo.setIndex(idx);
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3).setUsage(THREE.DynamicDrawUsage));
  geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3).setUsage(THREE.DynamicDrawUsage));
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, H / 2, 0), 6);
  const discs = solid(geo, glaze), pts = Array.from({ length: 121 }, (_, i) => new THREE.Vector2(radius(i / 120), (i / 120) * H));
  const inner = pts.slice(6).reverse().map((p) => new THREE.Vector2(Math.max(0.05, p.x - 0.09), p.y));
  const smooth = solid(new THREE.LatheGeometry([new THREE.Vector2(0, 0), ...pts, ...inner, new THREE.Vector2(0, 0.3)], 120), glaze);
  const curve = new Strand(100, 0.06, brass), axis = new Strand(1, 0.03, bone);
  group.add(discs, smooth, curve.mesh, axis.mesh, floor(shade, 0, 0.6));

  let last = '';
  const build = (n, sweep, grow) => {
    const id = `${n}|${sweep.toFixed(4)}|${grow.toFixed(3)}`;
    if (id === last) return;
    last = id;
    const gap = n < 30 ? 0.03 : 0.0;
    let p = 0;
    const put = (x, y, z, a, b, c) => { pos[p] = x; pos[p + 1] = y; pos[p + 2] = z; nor[p] = a; nor[p + 1] = b; nor[p + 2] = c; p += 3; };
    for (let d = 0; d < n; d++) {
      const g = ease(clamp(grow * 1.8 - (d / n) * 0.8)), r = Math.max(1e-3, radius((d + 0.5) / n) * g), y0 = (d / n) * H + gap / 2, y1 = ((d + 1) / n) * H - gap / 2;
      const arc = (y, rad, ny) => { for (let j = 0; j <= SEG; j++) { const a = (j / SEG) * sweep, c = Math.cos(a), s = -Math.sin(a); put(c * rad, y, s * rad, ny ? 0 : c, ny, ny ? 0 : s); } };
      arc(y0, r, 0); arc(y1, r, 0);
      arc(y1, r, 1); arc(y1, 0, 1);
      arc(y0, 0, -1); arc(y0, r, -1);
      put(0, y0, 0, 0, 0, 1); put(r, y0, 0, 0, 0, 1); put(0, y1, 0, 0, 0, 1); put(r, y1, 0, 0, 0, 1);
      const c = Math.cos(sweep), s = -Math.sin(sweep), nx = s, nz = -c;
      put(0, y0, 0, nx, 0, nz); put(c * r, y0, s * r, nx, 0, nz); put(0, y1, 0, nx, 0, nz); put(c * r, y1, s * r, nx, 0, nz);
    }
    geo.setDrawRange(0, n * (SEG * 18 + 12));
    geo.attributes.position.needsUpdate = geo.attributes.normal.needsUpdate = true;
  };
  let n = 8, vol = 0, now = 0;
  return {
    group,
    steps: 5,
    readoutOn: (s) => s > 1.7,
    readout: () => (now < 2.5 ? `<i>n</i> = ${n} rectangles` : `<i>n</i> = ${n}&ensp; discs ${vol.toFixed(3)}&ensp; exact ${exact.toFixed(3)}`),
    update(s, { time, px, py }) {
      now = s;
      const whole = 1 - span(s, 0, 0.45), sweep = span(s, 2.15, 3);
      n = s <= 3 ? 8 : Math.round(lerp(8, MAX, ease(s - 3) ** 1.3));
      vol = 0;
      for (let i = 0; i < n; i++) vol += Math.PI * radius((i + 0.5) / n) ** 2 * (H / n);
      smooth.visible = whole > 0.001;
      smooth.scale.set(Math.max(whole, 1e-3), 1, Math.max(whole, 1e-3));
      smooth.rotation.y = time * 0.1;
      discs.visible = s > 1.05;
      if (discs.visible) build(n, Math.max(0.012, sweep * Math.PI * 2), span(s, 1.1, 1.95));
      curve.set((u) => [radius(u) + 0.02, u * H, 0.03], 0, span(s, 0.35, 0.95), 1 - span(s, 3.0, 3.6));
      axis.set((u) => [0, lerp(0, H + 0.6, u), 0], 0, span(s, 0.3, 0.7), 1);
      return {
        at: keys(s, [[0, 3, 0], [0.5, 3.1, 0], [0.5, 3.1, 0], [0, 3, 0], [0, 3, 0]]), az: keys(s, [-20, -8, -16, 28, -14]) + px * 10, el: keys(s, [14, 4, 8, 24, 16]) + py * 6,
        w: keys(s, [5, 4.6, 4.6, 5, 5]), h: keys(s, [7, 7.4, 7.4, 7.4, 7.2]),
      };
    },
  };
}
