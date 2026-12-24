// One helix. End on it is a circle, side on it is sine, from above it is cosine.
import { THREE, matte, glazed, Strand, keys, span, lerp, phase } from '../stage.js';

const R = 1.9, TURNS = 2.5, L = 11, TAU = Math.PI * 2;
export default function trigonometry() {
  const group = new THREE.Group();
  const wine = glazed('#8f1d38'), navy = glazed('#24365f'), ivory = glazed('#fbf0df'), pale = matte('#f7dcd3');
  let k = 1;
  const at = (th) => [(th / (TURNS * TAU) - 0.5) * L * k, R * Math.sin(th), -R * Math.cos(th)];
  const helix = new Strand(220, 0.1, wine), axis = new Strand(1, 0.035, ivory), arm = new Strand(1, 0.055, ivory), sin = new Strand(1, 0.075, navy), cos = new Strand(1, 0.075, ivory);
  const wall = new Strand(160, 0.05, navy), ground = new Strand(160, 0.05, ivory), xh = new Strand(1, 0.02, pale), xv = new Strand(1, 0.02, pale);
  group.add(...[helix, axis, arm, sin, cos, wall, ground, xh, xv].map((o) => o.mesh));
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.24, 40, 24), ivory);
  ball.castShadow = true;
  const ticks = Array.from({ length: 12 }, (_, i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(i % 3 ? 0.07 : 0.11, 20, 14), pale); group.add(m); return m; });
  const low = -2.75, back = -3.3;
  // Two painted boards catch the projections.
  const board = (h, color) => new THREE.Mesh(new THREE.PlaneGeometry(L + 1.8, h), new THREE.MeshBasicMaterial({ color, transparent: true, toneMapped: false }));
  const wl = board(5.5, '#f0c0ba'), fl = board(5.9, '#d99792');
  wl.position.set(0, low + 2.75, back);
  fl.rotation.x = -Math.PI / 2;
  fl.position.set(0, low, back + 2.95);
  group.add(ball, fl, wl);
  let angle = 0;
  return {
    group,
    steps: 5,
    readout: () => { const d = ((angle * 180) / Math.PI) % 360; return `<i>θ</i> = ${d.toFixed(0)}°&ensp; sin <i>θ</i> = ${Math.sin(angle).toFixed(3).replace('-', '−')}&ensp; cos <i>θ</i> = ${Math.cos(angle).toFixed(3).replace('-', '−')}`; },
    readoutOn: (s) => s > 0.6,
    update(s, { time, px, py, portrait }) {
      k = keys(s, [1, 0.0, 1, 1, 1]);
      const circle = Math.min(span(s, 0.5, 1), 1 - span(s, 1, 1.5)), both = Math.max(phase(s, 3), 1 - span(s, 0, 0.4));
      const lap = circle > 0.5 ? TAU : TURNS * TAU;
      angle = (time * 0.55) % (circle > 0.5 ? TAU : TURNS * TAU);
      helix.set((u) => at(u * TURNS * TAU));
      const p = at(angle), x = p[0];
      ball.position.fromArray(p);
      axis.set((u) => [lerp(-L / 2 - 0.8, L / 2 + 0.8, u) * k, 0, 0], 0, k > 0.02 ? 1 : 0);
      arm.set((u) => [x, p[1] * u, p[2] * u]);
      sin.set((u) => [x, p[1] * u, p[2]], 0, Math.max(circle, span(s, 1.4, 2) * (1 - span(s, 2.4, 3))) > 0.05 && Math.abs(p[1]) > 0.02 ? 1 : 0);
      cos.set((u) => [x, 0, p[2] * u], 0, Math.max(circle, span(s, 2.4, 3)) > 0.05 && Math.abs(p[2]) > 0.02 ? 1 : 0);
      xh.set((u) => [0, 0, lerp(-2.7, 2.7, u)], 0, circle > 0.02 ? 1 : 0, circle);
      xv.set((u) => [0, lerp(-2.7, 2.7, u), 0], 0, circle > 0.02 ? 1 : 0, circle);
      ticks.forEach((m, i) => { const q = at((i / 12) * TAU), g = 1.0; m.visible = circle > 0.02; m.scale.setScalar(Math.max(circle, 1e-3)); m.position.set(0.1, q[1] * g, q[2] * g); });
      wall.set((u) => { const q = at(u * TURNS * TAU); return [q[0], q[1], back + 0.05]; }, 0, both);
      ground.set((u) => { const q = at(u * TURNS * TAU); return [q[0], low + 0.05, q[2]]; }, 0, both);
      fl.material.opacity = wl.material.opacity = both;
      fl.visible = wl.visible = both > 0.01;
      return {
        at: keys(s, [[0, -0.4, -0.4], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, -0.5, -0.6]]),
        az: keys(s, [38, 90, 0, 0, 34]) + px * keys(s, [9, 4, 5, 3, 9]), el: keys(s, [22, 0, 0, 89, 24]) + py * keys(s, [6, 3, 4, 1, 6]),
        w: keys(s, portrait ? [10.4, 5.8, 11.6, 11.6, 11.5] : [12.5, 6.5, 13, 13, 13.5]), h: keys(s, [7, 5.8, 6, 6, 8]),
      };
    },
  };
}
