// Seventy-two dice: every way a pair can land.
import { THREE, floor, glazed, Swarm, keys, rng, span } from '../stage.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const D = 0.62;
function dieGeometry() {
  const paint = (g, c) => {
    const k = new THREE.Color(c), n = g.attributes.position.count, a = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) k.toArray(a, i * 3);
    g = g.index ? g.toNonIndexed() : g;
    const m = g.attributes.position.count, b = new Float32Array(m * 3);
    for (let i = 0; i < m; i++) k.toArray(b, i * 3);
    g.setAttribute('color', new THREE.BufferAttribute(b, 3));
    g.deleteAttribute('uv');
    return g;
  };
  const parts = [paint(new RoundedBoxGeometry(D, D, D, 4, D * 0.15), '#ffffff')];
  const q = D * 0.25, P = { 1: [[0, 0]], 2: [[-q, -q], [q, q]], 3: [[-q, -q], [0, 0], [q, q]], 4: [[-q, -q], [q, q], [-q, q], [q, -q]], 5: [[-q, -q], [q, q], [-q, q], [q, -q], [0, 0]], 6: [[-q, -q], [q, q], [-q, q], [q, -q], [-q, 0], [q, 0]] };
  // Opposite faces add to seven.
  const side = { 1: [0, 0, 0], 6: [Math.PI, 0, 0], 2: [Math.PI / 2, 0, 0], 5: [-Math.PI / 2, 0, 0], 3: [0, 0, -Math.PI / 2], 4: [0, 0, Math.PI / 2] };
  for (const n in P) for (const [x, z] of P[n]) {
    const pip = new THREE.CylinderGeometry(n === '1' ? D * 0.12 : D * 0.088, n === '1' ? D * 0.12 : D * 0.088, 0.012, 18).translate(x, D / 2 + 0.001, z);
    parts.push(paint(pip.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...side[n]))), n === '1' ? '#b5281e' : '#1d2230'));
  }
  return mergeGeometries(parts);
}
// Rotation that brings a value to the top.
const UP = { 1: [0, 0, 0], 6: [Math.PI, 0, 0], 2: [-Math.PI / 2, 0, 0], 5: [Math.PI / 2, 0, 0], 3: [0, 0, Math.PI / 2], 4: [0, 0, -Math.PI / 2] };
const FRONT = { 1: [Math.PI / 2, 0, 0], 6: [-Math.PI / 2, 0, 0], 2: [0, 0, 0], 5: [Math.PI, 0, 0], 3: [0, -Math.PI / 2, 0], 4: [0, Math.PI / 2, 0] };

export default function probability({ shade }) {
  const group = new THREE.Group(), rand = rng(8);
  const dice = [];
  for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) for (const second of [0, 1]) {
    dice.push({ a, b, second, v: second ? b : a, air: [(rand() - 0.5) * 8.6, 0.8 + rand() * 6.6, (rand() - 0.5) * 4, rand() * 6, rand() * 6, rand() * 6, 0.95 + rand() * 0.75], k: rand() });
  }
  const cream = new THREE.Color('#fbf2df'), gold = new THREE.Color('#f0b440'), tint = new THREE.Color();
  const swarm = new Swarm(dieGeometry(), glazed('#ffffff', { vertexColors: true, roughness: 0.3 }), 72, dice.map(() => cream));
  group.add(swarm.mesh, floor(shade, 0, 0.55));
  const y = D / 2, gapX = 1.62, gapZ = 1.02;
  const grid = (d) => [(d.b - 3.5) * gapX + (d.second ? 0.33 : -0.33), y, (d.a - 3.5) * gapZ, ...UP[d.v], 1];
  const level = (d) => { const sum = d.a + d.b; return sum <= 7 ? d.a - 1 : 6 - d.a; };
  const stack = (d) => [(d.a + d.b - 7) * 0.8, y + level(d) * 2 * (D + 0.035) + (d.second ? 0 : D + 0.02), 0, ...FRONT[d.v], 1];
  const kept = (d) => (d.a === 6 ? [(d.b - 3.5) * gapX * 0.98 + (d.second ? 0.36 : -0.36), y, 0, ...UP[d.v], 1.08] : [stack(d)[0], stack(d)[1] - 1.5, -1.5, ...FRONT[d.v], 0]);
  return {
    group,
    steps: 4,
    update(s, { time, px, py, portrait }) {
      const drift = (i) => { const [x, h, z, a, b, c, k] = dice[i].air; return [x, h + Math.sin(time * 0.6 + a * 3) * 0.12, z, a + time * 0.16, b + time * 0.12, c, k]; };
      swarm.update(s, [drift, (i) => grid(dice[i]), (i) => stack(dice[i]), (i) => kept(dice[i])], { delay: (i, a) => (a === 1 ? level(dice[i]) / 6 : dice[i].k), stretch: 0.5, arc: (i, a) => (a === 1 ? 1.2 : a === 2 && dice[i].a === 6 ? 0.9 : 0) });
      const seven = span(s, 1.8, 2.05) * (1 - span(s, 2.05, 2.4)), ten = span(s, 2.7, 3);
      dice.forEach((d, i) => swarm.mesh.setColorAt(i, tint.copy(cream).lerp(gold, d.a + d.b === 7 ? seven : d.a === 6 && d.b >= 4 ? ten : 0)));
      swarm.mesh.instanceColor.needsUpdate = true;
      return {
        at: keys(s, [[0, 3.6, 0], [0, 0, 0], [0, 3.7, 0], [0, 0.2, 0]]), az: keys(s, [-16, 14, -14, 10]) + px * 9, el: keys(s, [8, 55, 9, 42]) + py * 5,
        w: keys(s, portrait ? [8.4, 10.2, 9.4, 10] : [11, 11, 10.5, 11]), h: keys(s, [8.2, 7, 8.4, 3.5]),
      };
    },
  };
}
