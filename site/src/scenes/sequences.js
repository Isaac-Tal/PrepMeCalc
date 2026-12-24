// The sieve of Eratosthenes as a hundred columns, then a block filled by halves.
import { THREE, solid, floor, matte, glazed, keys, span, phase, lerp } from '../stage.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const G = 0.94, TALL = 2.6;
export default function sequences({ shade }) {
  const group = new THREE.Group(), board = new THREE.Group(), geo = new RoundedBoxGeometry(0.84, TALL, 0.84, 3, 0.06);
  group.add(board);
  const cv = document.createElement('canvas');
  cv.width = cv.height = 1280;
  const g = cv.getContext('2d');
  g.fillStyle = '#4a1f3f';
  g.font = '700 58px "Mona Sans Variable", sans-serif';
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  for (let n = 1; n <= 100; n++) g.fillText(n, (((n - 1) % 10) + 0.5) * 128, (((n - 1) / 10) | 0) * 128 + 66);
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const label = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false });
  const tones = { p: glazed('#f3a27a'), 1: matte('#f3dcc6'), 2: matte('#e9c7ae'), 3: matte('#d99f93'), 5: matte('#bd7484'), 7: matte('#9b5478') };
  const cells = Array.from({ length: 100 }, (_, i) => {
    const n = i + 1, by = [2, 3, 5, 7].find((p) => n !== p && n % p === 0) ?? (n === 1 ? 1 : 'p');
    const m = solid(geo, tones[by].clone()), x = i % 10, z = (i / 10) | 0, top = new THREE.PlaneGeometry(0.84, 0.84);
    const uv = top.attributes.uv;
    for (let k = 0; k < 4; k++) uv.setXY(k, (x + uv.getX(k)) / 10, 1 - (z + 1 - uv.getY(k)) / 10);
    const t = new THREE.Mesh(top, label);
    t.rotation.x = -Math.PI / 2;
    t.position.y = TALL / 2 + 0.004;
    m.add(t);
    m.position.set((x - 4.5) * G, 0, (z - 4.5) * G);
    board.add(m);
    return { n, by, m, x, z, base: new THREE.Color('#f3dcc6'), to: tones[by].color.clone() };
  });
  // 1/2, 1/4, 1/8 ... each box is half of what the last one left empty.
  const S = 4.2, halves = [], cols = ['#f3a27a', '#f3dcc6', '#bd7484', '#e9c7ae', '#f0b440', '#d99f93', '#f3dcc6', '#f3a27a', '#bd7484'];
  let lo = [0, 0, 0], size = [1, 1, 1];
  for (let i = 0; i < 9; i++) {
    const ax = [0, 2, 1][i % 3], d = [...size];
    d[ax] /= 2;
    const b = solid(new RoundedBoxGeometry(d[0] * S - 0.035, d[1] * S - 0.035, d[2] * S - 0.035, 3, 0.03), glazed(cols[i]));
    b.userData.c = [0, 1, 2].map((k) => (lo[k] + d[k] / 2 - (k === 1 ? 0 : 0.5)) * S);
    group.add(b);
    halves.push(b);
    lo = lo.map((v, k) => (k === ax ? v + d[k] : v));
    size = d;
  }
  group.add(floor(shade, -TALL / 2, 0.6));
  const when = { 1: 1.35, 2: 1.1, 3: 1.55, 5: 2.1, 7: 2.5 };
  let left = 100;
  return {
    group,
    steps: 5,
    readoutOn: (s) => s > 0.7 && s < 3.3,
    readout: () => `<b>${left}</b> still standing`,
    update(s, { time, px, py, portrait }) {
      const gone = span(s, 3.0, 3.45), wave = 1 - span(s, 0, 0.8);
      left = 0;
      board.visible = gone < 1;
      for (const c of cells) {
        const sink = c.by === 'p' ? 0 : span(s, when[c.by] + (c.n / 100) * 0.28, when[c.by] + 0.14 + (c.n / 100) * 0.28);
        if (sink < 0.5) left++;
        const d = Math.hypot(c.x - 4.5, c.z - 4.5), prime = c.by === 'p' ? span(s, 2.6, 3) * 0.5 : 0;
        c.m.position.y = wave * Math.sin(d * 0.95 - time * 0.9) * 0.62 - sink * (TALL * 0.8) + prime - gone * (4 + d * 0.3);
        c.m.material.color.copy(c.base).lerp(c.to, c.by === 'p' ? Math.max(wave * 0, span(s, 2.4, 3)) : sink);
        // Columns pass through the floor, so hide what is fully below.
        c.m.visible = c.m.position.y > -TALL;
      }
      halves.forEach((b, i) => {
        const t = span(s, 3.3 + i * 0.065, 3.5 + i * 0.065), c = b.userData.c;
        b.visible = t > 0.001;
        b.position.set(c[0] + (i % 3 === 0 ? 1 : 0) * (1 - t) * 3, c[1] - TALL / 2 + 0.02 + (1 - t) * 4, c[2] + (i % 3 === 1 ? 1 : 0) * (1 - t) * 3);
        b.scale.setScalar(Math.max(1e-3, Math.min(1, t * 3)));
      });
      return {
        at: keys(s, [[0, 0.6, 0], [0, 0.8, 0], [0, 0.4, 0], [0, 0.4, 0], [0, 0.75, 0]]), az: keys(s, [38, 0, 18, 32, 38]) + px * 8, el: keys(s, [30, 70, 48, 40, 26]) + py * 6,
        w: keys(s, portrait ? [12.6, 10.4, 12, 13, 7] : [14, 11.5, 13, 14, 9]), h: keys(s, [9.4, 10.6, 9.4, 9.4, 6.4]),
      };
    },
  };
}
