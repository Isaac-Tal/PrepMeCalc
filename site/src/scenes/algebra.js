// Loose letters assemble into a quadratic, then rearrange themselves into the quadratic formula.
import { THREE, solid, catcher, glazed, ease, clamp, lerp, keys, rng } from '../stage.js';
import { typeset, glyphGeo, barGeo, radGeo } from './type3d.js';

const f = (a, b) => ({ frac: [a, b] }), sq = { sup: '2' }, br = { br: 1 };
const equations = (tall) => [
  ['ax', sq, '+bx+c=0'],
  ['x', sq, '+', f(['b'], ['a']), 'x', '=−', f(['c'], ['a'])],
  ['x', sq, '+', f(['b'], ['a']), 'x+', f(['b', sq], ['4a', sq]), ...(tall ? [br] : []), '=', f(['b', sq], ['4a', sq]), '−', f(['c'], ['a'])],
  ['(', 'x+', f(['b'], ['2a']), ')', { sup: '2', h: 0.62 }, '=', f(['b', sq, '−4ac'], ['4a', sq])],
  ['x=', f(['−b±', { root: ['b', sq, '−4ac'] }], ['2a'])],
];
const EXTRA = ['y', 'n', '3', '5', '7', '8', '+', '=', 'x', '9', '6', 'y', 'b', '1'];

export default function algebra({ shade }) {
  const group = new THREE.Group();
  const mats = {
    a: glazed('#f2b935'), b: glazed('#ee7d5b'), c: glazed('#8fc1e8'), _: glazed('#f6f2e6'),
  };
  const wall = catcher(shade, 0.5);
  wall.position.z = -0.75;
  group.add(wall);

  const layouts = [false, true].map((tall) => {
    const eqs = equations(tall).map(typeset);
    // Follow each letter through the steps: the nth b in one line becomes the nth b in the next.
    const tracks = [];
    eqs.forEach((eq, step) => {
      const count = {};
      for (const p of eq.out) {
        const n = (count[p.t] = (count[p.t] ?? -1) + 1), id = p.t + n;
        let tr = tracks.find((t) => t.id === id);
        if (!tr) tracks.push((tr = { id, t: p.t, at: [] }));
        tr.at[step] = p;
      }
    });
    return { eqs, tracks };
  });

  const rand = rng(11), pieces = [];
  const ids = [...new Set(layouts.flatMap((l) => l.tracks.map((t) => t.id)))];
  const geo = (t) => (t === 'bar' ? barGeo() : t === 'rad' ? radGeo() : glyphGeo(t));
  const loose = (i, n) => {
    // Scattered over a wide, shallow cloud, denser below the title.
    const a = i * 2.39996, r = Math.sqrt((i + 0.6) / n);
    return { x: Math.cos(a) * r, y: Math.sin(a) * r, z: rand() * 1.6 + 0.1, rx: (rand() - 0.5) * 1.3, ry: (rand() - 0.5) * 1.5, rz: (rand() - 0.5) * 1.5, k: 0.85 + rand() * 0.9 };
  };
  const firstIds = ids.filter((id) => !/^(bar|rad)/.test(id)).slice(0, 22), total = firstIds.length + EXTRA.length;
  let li = 0;
  for (const id of ids) {
    const t = id.replace(/\d+$/, (m) => (/^\d/.test(id) ? id[0] : '')) || id[0], mesh = solid(geo(t), mats[t] ?? mats._);
    pieces.push({ id, mesh, free: firstIds.includes(id) ? loose(li++, total) : null, spin: rand() - 0.5, lag: rand() });
    group.add(mesh);
  }
  for (const t of EXTRA) {
    const mesh = solid(geo(t), mats[t] ?? mats._);
    pieces.push({ mesh, free: loose(li++, total), spin: rand() - 0.5, lag: rand() });
    group.add(mesh);
  }

  const HIDE = 1e-3;
  const pose = (p, step, L, tall, time) => {
    if (step === 0) {
      if (!p.free) return { x: 0, y: 0, z: -0.6, rx: 0, ry: 0, rz: 0, sx: HIDE, sy: HIDE };
      const q = p.free, bob = Math.sin(time * 0.5 + p.lag * 9) * 0.06;
      return { x: q.x * (tall ? 2.1 : 3.9), y: q.y * (tall ? 2.6 : 1.75) + bob, z: q.z, rx: q.rx + Math.sin(time * 0.31 + p.lag * 7) * 0.12, ry: q.ry + Math.sin(time * 0.27 + p.lag * 5) * 0.16, rz: q.rz, sx: q.k, sy: q.k };
    }
    const g = p.id && L.byId[p.id]?.at[step - 1];
    if (g) return { x: g.x, y: g.y, z: 0, rx: 0, ry: 0, rz: 0, sx: g.sx, sy: g.sy, on: 1 };
    return null;
  };
  for (const L of layouts) L.byId = Object.fromEntries(L.tracks.map((t) => [t.id, t]));

  return {
    group,
    steps: 6,
    wide: () => 1,
    update(s, { time, px, py, portrait }) {
      const L = layouts[portrait ? 1 : 0], i = Math.min(4, Math.floor(s)), t = s - i;
      for (const p of pieces) {
        let a = pose(p, i, L, portrait, time), b = pose(p, i + 1, L, portrait, time);
        const show = a || b;
        p.mesh.visible = !!show;
        if (!show) continue;
        // A letter that is not in this line shrinks away where it stood, or grows out of its place.
        if (!a) a = { ...b, z: -0.5, sx: HIDE, sy: HIDE };
        if (!b) b = { ...a, z: i === 0 ? a.z : -0.5, y: i === 0 ? a.y - 1.2 : a.y, sx: HIDE, sy: HIDE };
        const u = ease(clamp((t - p.lag * 0.28) / 0.72)), hop = 4 * u * (1 - u);
        const moved = Math.min(1, Math.hypot(a.x - b.x, a.y - b.y));
        const m = p.mesh;
        m.position.set(lerp(a.x, b.x, u), lerp(a.y, b.y, u) + hop * p.spin * 0.5 * moved, lerp(a.z, b.z, u) + hop * (0.5 + p.lag) * moved);
        m.rotation.set(lerp(a.rx, b.rx, u) + hop * p.spin * moved, lerp(a.ry, b.ry, u) + hop * p.spin * 1.6 * moved, lerp(a.rz, b.rz, u));
        const sx = lerp(a.sx, b.sx, u), sy = lerp(a.sy, b.sy, u);
        m.scale.set(sx, sy, Math.min(1, Math.max(sy, HIDE) * (/^(bar)/.test(p.id ?? '') ? 20 : 1)));
      }
      const w = [portrait ? 4.2 : 7.6, ...L.eqs.map((e) => e.w)], h = [portrait ? 6 : 3.6, ...L.eqs.map((e) => Math.max(e.h, 1.5))];
      return {
        at: [0, 0, 0], az: keys(s, [-14, -20, -10, 12, 18, -16]) + px * 7, el: keys(s, [6, 10, 14, 8, 12, 10]) + py * 5,
        w: keys(s, w) * 1.06, h: keys(s, h) * 1.1,
      };
    },
  };
}
