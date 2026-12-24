// Graph paper that lies flat for lines and a circle, then lifts into a bowl.
import { THREE, floor, matte, glazed, Strand, keys, phase, lerp, clamp, span } from '../stage.js';

const R = 6, CX = 1;
export default function coordinate({ shade }) {
  const group = new THREE.Group(), add = (...o) => group.add(...o);
  const ivory = matte('#efe8d3'), axis = matte('#fbf7ea'), coral = glazed('#ef7a55'), sun = glazed('#f0bc48'), sky = glazed('#a5d6cf');
  let lift = 1, cx = 0;
  const height = (x, z) => (lift < 1e-3 ? 0 : (lift * ((x - cx) ** 2 + z * z)) / 9);
  const pt = (x, y, up = 0) => [x, height(x, -y) + up, -y];

  const grid = [];
  for (let i = -R; i <= R; i++) {
    const mat = i === 0 ? axis : ivory, r = i === 0 ? 0.05 : 0.022;
    grid.push([new Strand(36, r, mat), (u) => pt(lerp(-R, R, u), i)], [new Strand(36, r, mat), (u) => pt(i, lerp(-R, R, u))]);
  }
  grid.forEach(([g]) => add(g.mesh));
  const line1 = new Strand(40, 0.075, coral), line2 = new Strand(40, 0.075, sky), circle = new Strand(96, 0.095, sun), arm = new Strand(1, 0.05, sun);
  const run = new Strand(1, 0.05, axis), rise = new Strand(1, 0.05, axis);
  add(line1.mesh, line2.mesh, circle.mesh, arm.mesh, run.mesh, rise.mesh);
  const ball = (m, r = 0.2) => { const b = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 20), m); b.castShadow = true; add(b); return b; };
  const p1 = ball(coral), p2 = ball(coral), hit = ball(sun, 0.23), walker = ball(sun, 0.2);
  const ground = floor(shade, -1.1, 0.5);
  add(ground);

  const put = (b, x, y, k) => { b.visible = k > 0.01; b.position.fromArray(pt(x, y, 0.06)); b.scale.setScalar(Math.max(k, 1e-3)); };
  return {
    group,
    steps: 5,
    update(s, { time, px, py, portrait }) {
      const flat = phase(s, 0), up = phase(s, 3);
      lift = lerp(1, 0, flat) + up * 0.95;
      cx = lerp(0, CX, clamp(s));
      grid.forEach(([g, fn]) => g.set(fn));
      const a = span(s, 0.55, 1), gone = 1 - span(s, 1.0, 1.4), b = span(s, 1.35, 1.95), c = span(s, 2.15, 3), fade = 1 - span(s, 2.1, 2.7);
      put(p1, -3, -2, a * fade);
      put(p2, 3, 1, a * fade);
      run.set((u) => pt(lerp(-3, 3, u), -2, 0.04), 0, span(s, 0.7, 0.9), gone);
      rise.set((u) => pt(3, lerp(-2, 1, u), 0.04), 0, span(s, 0.85, 1), gone);
      line1.set((u) => pt(lerp(-6, 6, u), lerp(-6, 6, u) / 2 - 0.5, 0.05), 0, a, fade);
      line2.set((u) => pt(lerp(-2, 4, u), -2 * lerp(-2, 4, u) + 2, 0.05), 0, b, fade);
      put(hit, CX, 0, Math.max(b, c) * (1 - up));
      const ring = (u) => pt(CX + 4 * Math.cos(u * 2 * Math.PI), 4 * Math.sin(u * 2 * Math.PI), 0.06);
      const hero = 1 - span(s, 0, 0.6);
      circle.set(ring, 0, Math.max(c, hero));
      const w = c < 1 ? c : (time * 0.06) % 1, end = ring(w);
      walker.visible = c > 0.01;
      walker.position.fromArray(end);
      walker.scale.setScalar(Math.max(1e-3, span(s, 2.1, 2.3)));
      arm.set((u) => [lerp(CX, end[0], u), lerp(height(CX, 0) + 0.06, end[1], u), lerp(0, end[2], u)], 0, c * (1 - up) > 0.01 ? 1 : 0, 1 - up);
      ground.position.y = -1.1;
      return {
        at: [0, keys(s, [1.9, 0, 0, 0, 2.2]), 0], az: keys(s, [28 , 0, 0, -8, -34]) + px * 9, el: keys(s, [24, 88, 80, 58, 20]) + py * 6,
        w: keys(s, portrait ? [13, 12.6, 12.6, 12.8, 14] : [16, 13, 13, 13.5, 16]), h: keys(s, [9.5, 12.8, 12.6, 11.5, 10]),
      };
    },
  };
}
