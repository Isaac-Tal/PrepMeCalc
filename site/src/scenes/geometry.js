// A dodecahedron unfolds, 25 blocks prove Pythagoras, and a cone, ball and can compare volumes.
import { THREE, solid, floor, matte, glazed, ease, clamp, keys, lerp, phase, span, Swarm, rng } from '../stage.js';

function dodecahedron(size) {
  const g = (1 + Math.sqrt(5)) / 2, V = [], N = [];
  for (const a of [-1, 1]) for (const b of [-1, 1]) {
    for (const c of [-1, 1]) V.push([a, b, c]);
    V.push([0, a / g, b * g], [a / g, b * g, 0], [a * g, 0, b / g]);
    N.push([a, 0, b * g], [0, a * g, b], [a * g, b, 0]);
  }
  const v = V.map((p) => new THREE.Vector3(...p)), n = N.map((p) => new THREE.Vector3(...p).normalize());
  // Stand it on one face.
  const q = new THREE.Quaternion().setFromUnitVectors(n[0], new THREE.Vector3(0, -1, 0));
  [...v, ...n].forEach((p) => p.applyQuaternion(q));
  const top = Math.max(...n.map((k) => Math.max(...v.map((p) => p.dot(k)))));
  v.forEach((p) => p.multiplyScalar(size / top));
  const faces = n.map((k) => {
    const pts = [...v].sort((a, b) => b.dot(k) - a.dot(k)).slice(0, 5), c = pts.reduce((s, p) => s.add(p), new THREE.Vector3()).multiplyScalar(0.2);
    const ex = pts[0].clone().sub(c).normalize(), ey = k.clone().cross(ex);
    pts.sort((a, b) => Math.atan2(a.clone().sub(c).dot(ey), a.clone().sub(c).dot(ex)) - Math.atan2(b.clone().sub(c).dot(ey), b.clone().sub(c).dot(ex)));
    return { k, c, ex, ey, pts };
  });
  return faces;
}

export default function geometry({ shade }) {
  const group = new THREE.Group();
  const white = matte('#f7f1e3'), ink = glazed('#27406b'), brick = glazed('#c4472f');
  const mats = [white, ink, brick];

  // --- the unfolding solid ---
  const net = new THREE.Group(), SIZE = 1.9, faces = dodecahedron(SIZE);
  group.add(net);
  const parent = faces.map(() => -1), depth = faces.map(() => 0), order = [0], shared = (a, b) => faces[a].pts.filter((p) => faces[b].pts.includes(p));
  const base = faces[0].k;
  faces.forEach((f, i) => { if (i && shared(0, i).length === 2) { parent[i] = 0; depth[i] = 1; order.push(i); } });
  // The second ring all hang from the same side of their neighbour, so the flat net never overlaps.
  faces.forEach((f, i) => {
    if (parent[i] >= 0 || i === 0) return;
    const p = faces.findIndex((g, j) => depth[j] === 1 && shared(j, i).length === 2 && base.clone().cross(g.k).dot(f.k) > 0);
    if (p >= 0) { parent[i] = p; depth[i] = 2; order.push(i); }
  });
  faces.forEach((f, i) => {
    if (i && parent[i] < 0) { parent[i] = faces.findIndex((g, j) => depth[j] === 2 && shared(j, i).length === 2); depth[i] = 3; order.push(i); }
  });
  const T = 0.1;
  const panels = faces.map((f, i) => {
    const s = new THREE.Shape(f.pts.map((p) => { const d = p.clone().sub(f.c).multiplyScalar(0.955); return new THREE.Vector2(d.dot(f.ex), d.dot(f.ey)); }));
    const geo = new THREE.ExtrudeGeometry(s, { depth: T, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 3 }).translate(0, 0, -T);
    geo.applyMatrix4(new THREE.Matrix4().makeBasis(f.ex, f.ey, f.k).setPosition(f.c));
    const m = solid(geo, mats[depth[i] === 1 ? 0 : depth[i] === 2 ? 1 : 2]);
    m.matrixAutoUpdate = false;
    net.add(m);
    if (i) {
      const [a, b] = shared(parent[i], i), ax = b.clone().sub(a).normalize(), kp = faces[parent[i]].k;
      const angle = Math.acos(clamp(f.k.dot(kp), -1, 1)), sign = f.k.clone().applyAxisAngle(ax, angle).dot(kp) > 0.999 ? 1 : -1;
      m.userData = { a, ax, angle: angle * sign };
    }
    return m;
  });
  // The blocks pour from the two small squares into the big one and back, with a rest at each end.
  const pour = (time) => { const t = time % 11; return t < 4 ? 1 : t < 5.6 ? 1 - (t - 4) / 1.6 : t < 8 ? 0 : t < 9.6 ? (t - 8) / 1.6 : 1; };
  const R = new THREE.Matrix4(), H = new THREE.Matrix4();
  const fold = (open) => {
    for (const i of order) {
      const m = panels[i];
      if (!i) { m.matrix.identity(); continue; }
      const { a, ax, angle } = m.userData, t = ease(clamp(open * 1.7 - (3 - depth[i]) * 0.23));
      H.makeTranslation(a.x, a.y, a.z).multiply(R.makeRotationAxis(ax, angle * t)).multiply(R.makeTranslation(-a.x, -a.y, -a.z));
      m.matrix.multiplyMatrices(panels[parent[i]].matrix, H);
    }
  };

  // --- 9 + 16 = 25 ---
  const U = 0.78, py3 = new THREE.Group();
  group.add(py3);
  const tri = new THREE.Shape([[0, 0], [4 * U, 0], [0, 3 * U]].map((p) => new THREE.Vector2(...p)));
  const slab = solid(new THREE.ExtrudeGeometry(tri, { depth: 0.3, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02 }), white);
  slab.rotation.x = -Math.PI / 2;
  py3.add(slab);
  const rand = rng(5), spins = Array.from({ length: 25 }, () => [rand(), rand(), rand()]), th = Math.atan2(3, 4), G = 0.03;
  const small = (i) => (i < 9 ? [-(((i / 3) | 0) + 0.5) * U - G, U / 2, -((i % 3) + 0.5) * U] : [(((i - 9) % 4) + 0.5) * U, U / 2, ((((i - 9) / 4) | 0) + 0.5) * U + G]);
  const big = (i) => {
    // The square on the long side, from (4,0) up to (0,3), growing away from the corner.
    const u = ((i % 5) + 0.5) * U, w = (((i / 5) | 0) + 0.5) * U + G, x = 4 * U - u * Math.cos(th) + w * Math.sin(th), z = u * Math.sin(th) + w * Math.cos(th);
    return [x, U / 2, -z];
  };
  const box = new THREE.BoxGeometry(U * 0.94, U * 0.94, U * 0.94);
  const blocks = new Swarm(box, glazed('#ffffff'), 25, spins.map((_, i) => new THREE.Color(i < 9 ? '#c4472f' : '#27406b')));
  py3.add(blocks.mesh);

  // --- 1 : 2 : 3 ---
  const trio = new THREE.Group(), r = 1.35;
  group.add(trio);
  const cone = solid(new THREE.ConeGeometry(r, 2 * r, 96), brick), ball = solid(new THREE.SphereGeometry(r, 64, 48), white), can = solid(new THREE.CylinderGeometry(r, r, 2 * r, 96), ink);
  trio.add(cone, ball, can);
  group.add(floor(shade, 0, 0.5));

  return {
    group,
    steps: 4,
    update(s, { time, px, py, portrait }) {
      const open = s < 1 ? s : 1, out = span(s, 1, 1.45);
      net.visible = out < 1;
      net.position.y = SIZE + 0.02;
      net.scale.setScalar(Math.max(1e-3, 1 - out));
      net.position.y = (SIZE + 0.02) * (1 - out);
      net.rotation.y = 0.3 + s * 0.6 + time * 0.12 * (1 - span(s, 0, 0.3));
      if (net.visible) fold(open);

      const inn = span(s, 1.3, 1.6), go = pour(time), away = span(s, 2.05, 2.4);
      py3.visible = inn > 0 && away < 1;
      if (py3.visible) {
        py3.scale.setScalar(Math.max(1e-3, inn * (1 - away)));
        py3.position.set(-0.75, 0, 0.6);
        blocks.update(go, [(i) => [...small(i), 0, 0, 0, 1], (i) => [...big(i), 0, Math.PI / 2 - th + Math.PI / 2, 0, 1]], { delay: (i) => i / 25, stretch: 0.55, arc: (i) => 1.6 + spins[i][0] });
      }
      trio.visible = s > 2.3;
      const wide = 3.0;
      [cone, ball, can].forEach((m, i) => {
        const t = span(s, 2.35 + i * 0.12, 2.75 + i * 0.12);
        m.position.set((i - 1) * wide, r + (1 - t) * 5, 0);
        m.scale.setScalar(Math.max(1e-3, Math.min(1, t * 2)));
      });
      return {
        at: keys(s, [[0, 1.9, 0], [0, 0, 0], [1.1, 0.2, -0.9], [0, 1.2, 0]]), az: keys(s, [-24, -10, 14, -18]) + px * 9, el: keys(s, [17, 62, 48, 17]) + py * 6,
        w: keys(s, portrait ? [5.4, 12, 8.6, 9.2] : [7, 13, 9.6, 9.8]), h: keys(s, [5, 11.5, 7.4, 4.6]),
      };
    },
  };
}
