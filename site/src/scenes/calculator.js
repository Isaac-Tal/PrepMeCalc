// A graphing calculator, modelled key by key, with a working screen.
import { THREE, solid, floor, glazed, matte, keys, span, lerp } from '../stage.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { SCREEN, drawScreen, timeline } from '../pixelfont.js';

const W = 4.1, H = 8.9, D = 0.62;
const ROWS = [
  ['Y=', 'WINDOW', 'ZOOM', 'TRACE', 'GRAPH'], ['2ND', 'MODE', 'DEL'], ['ALPHA', 'X,T,θ,n', 'STAT'], ['MATH', 'APPS', 'PRGM', 'VARS', 'CLEAR'],
  ['x⁻¹', 'SIN', 'COS', 'TAN', '^'], ['x²', ',', '(', ')', '÷'], ['LOG', '7', '8', '9', '×'], ['LN', '4', '5', '6', '−'], ['STO→', '1', '2', '3', '+'], ['ON', '0', '.', '(−)', 'ENTER'],
];
const PX = 0.7, PY = 0.462, TOP = 0.28;
const keyAt = (r, c) => [(c - 2) * PX, TOP - r * PY - (r > 0 ? 0.05 : 0), 0];
const kind = (t) => (t === '2ND' ? 'blue' : t === 'ALPHA' ? 'green' : /^[\d.]$|^\(−\)$/.test(t) ? 'white' : /^(Y=|WINDOW|ZOOM|TRACE|GRAPH)$/.test(t) ? 'pale' : /^[÷×−+^]$|ENTER|CLEAR/.test(t) ? 'grey' : 'dark');

function outline(w, h, top, bottom) {
  const s = new THREE.Shape(), x = w / 2, y = h / 2, n = 0.09;
  s.moveTo(-x + top, y);
  s.lineTo(x - top, y);
  s.quadraticCurveTo(x, y, x, y - top);
  s.bezierCurveTo(x + 0.02, 0.6, x - n, -0.4, x - n, -y + bottom);
  s.quadraticCurveTo(x - n, -y, x - bottom - n, -y);
  s.lineTo(-x + bottom + n, -y);
  s.quadraticCurveTo(-x + n, -y, -x + n, -y + bottom);
  s.bezierCurveTo(-x + n, -0.4, -x - 0.02, 0.6, -x, y - top);
  s.quadraticCurveTo(-x, y, -x + top, y);
  return s;
}

export default function calculator({ shade, demos, dive }) {
  const group = new THREE.Group(), body = new THREE.Group();
  group.add(body);
  const shell = glazed('#b3261b', { roughness: 0.42, clearcoat: 0.35, envMapIntensity: 0.7 });
  const case_ = solid(new THREE.ExtrudeGeometry(outline(W, H, 0.45, 0.8), { depth: D, bevelEnabled: true, bevelSize: 0.13, bevelThickness: 0.16, bevelSegments: 8, curveSegments: 20 }).translate(0, 0, -D), shell);
  const face = D * 0 + 0.16;
  const glass = solid(new THREE.ExtrudeGeometry(outline(3.62, 3.25, 0.2, 0.24), { depth: 0.03, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02, curveSegments: 12 }), new THREE.MeshPhysicalMaterial({ color: '#11151a', roughness: 0.4, clearcoat: 0.5, clearcoatRoughness: 0.3, envMapIntensity: 0.5 }));
  glass.position.set(0, 2.55, face);
  body.add(case_, glass);

  // The screen
  const cv = document.createElement('canvas'), K = 3;
  cv.width = SCREEN.w * K;
  cv.height = SCREEN.h * K;
  const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const SW = 2.92, SH = (SW * 3) / 4, SY = 2.52;
  const lcd = new THREE.Mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }));
  lcd.position.set(0, SY, face + 0.056);
  body.add(lcd);

  // Keys, merged by colour
  const colors = { blue: '#4a86c5', green: '#5fa35f', white: '#f4f2ec', pale: '#d9d8d2', grey: '#8d9298', dark: '#23272d' }, geos = {};
  const label = document.createElement('canvas');
  label.width = 1024;
  label.height = 1400;
  const lg = label.getContext('2d'), LW = 3.75, LH = LW * (1400 / 1024), LY = -1.86;
  lg.textAlign = 'center';
  lg.textBaseline = 'middle';
  const text = (t, x, y, size, color) => {
    lg.fillStyle = color;
    lg.font = `600 ${size}px "Mona Sans Variable", sans-serif`;
    lg.fillText(t, (x / LW + 0.5) * 1024, (0.5 - (y - LY) / LH) * 1400);
  };
  ROWS.forEach((row, r) => row.forEach((t, c) => {
    const [x, y] = keyAt(r, c), k = kind(t), h = r === 0 ? 0.24 : 0.33;
    (geos[k] ??= []).push(new RoundedBoxGeometry(0.57, h, 0.22, 4, 0.075).translate(x, y, face + 0.04));
    text(t, x, y, t.length > 5 ? 22 : /^[\d]$/.test(t) ? 46 : t.length > 2 ? 28 : 38, k === 'white' || k === 'pale' ? '#1b2026' : '#ffffff');
  }));
  const [ax, ay] = [keyAt(1, 3.5)[0], (keyAt(1, 0)[1] + keyAt(2, 0)[1]) / 2];
  for (const [dx, dy, w, h] of [[0, 0.27, 0.46, 0.2], [0, -0.27, 0.46, 0.2], [-0.4, 0, 0.26, 0.36], [0.4, 0, 0.26, 0.36]]) geos.grey.push(new RoundedBoxGeometry(w, h, 0.2, 4, 0.07).translate(ax + dx, ay + dy, face + 0.04));
  for (const k in geos) body.add(solid(mergeGeometries(geos[k]), glazed(colors[k], { roughness: 0.45, clearcoat: 0.25 })));
  lg.textAlign = 'center';
  const lt = new THREE.CanvasTexture(label);
  lt.colorSpace = THREE.SRGBColorSpace;
  lt.anisotropy = 8;
  const labels = new THREE.Mesh(new THREE.PlaneGeometry(LW, LH), new THREE.MeshBasicMaterial({ map: lt, transparent: true, depthWrite: false, toneMapped: false }));
  labels.position.set(0, LY, face + 0.156);
  body.add(labels);
  // Name plate under the glass edge
  const plate = document.createElement('canvas');
  plate.width = 512;
  plate.height = 48;
  const pg = plate.getContext('2d');
  pg.fillStyle = '#e9ebe8';
  pg.font = '700 34px "Mona Sans Variable", sans-serif';
  pg.textBaseline = 'middle';
  pg.fillText('PrepMeCalc', 2, 26);
  const pt = new THREE.CanvasTexture(plate);
  pt.colorSpace = THREE.SRGBColorSpace;
  const name = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.16), new THREE.MeshBasicMaterial({ map: pt, transparent: true, toneMapped: false }));
  name.position.set(-0.6, 3.86, face + 0.057);
  body.add(name);

  const wall = floor(shade, 0, 0.45);
  wall.rotation.set(0, 0, 0);
  wall.position.set(0, 0, -2.1);
  group.add(wall);

  const run = timeline(demos.QUAD), total = run.reduce((a, r) => a + r[1], 0), menu = [{ lines: demos.PREPME[0].s, menu: 0 }];
  let shown = '';
  const show = (id, state, fill) => {
    if (id === shown) return;
    shown = id;
    g.setTransform(K, 0, 0, K, 0, 0);
    drawScreen(g, state);
    if (fill > 0) {
      g.fillStyle = dive;
      const h = SCREEN.h * fill;
      g.fillRect(0, (SCREEN.h - h) / 2, SCREEN.w, h);
    }
    tex.needsUpdate = true;
  };
  return {
    group,
    steps: 3,
    // s: 0 the hero, 1 QUAD finished, 2 inside the screen
    update(s, { time, px, py, portrait }) {
      const fill = span(s, 1.35, 1.7);
      if (s < 0.22) show(`m${Math.floor(time * 0.7) % 5}`, { ...menu[0], menu: Math.floor(time * 0.7) % 5 }, 0);
      else {
        let t = ((Math.min(s, 1.1) - 0.22) / 0.88) * total * 0.72, i = 0;
        while (i < run.length - 1 && t > run[i][1]) t -= run[i++][1];
        show(`q${i}f${fill.toFixed(2)}`, run[i][0], fill);
      }
      const calm = 1 - span(s, 0, 0.6);
      body.rotation.set(keys(s, [-0.5, -0.1, 0]) + Math.sin(time * 0.6) * 0.025 * calm, keys(s, [-0.52, 0.16, 0]) + Math.sin(time * 0.45) * 0.05 * calm + px * 0.12 * (1 - span(s, 1, 1.6)), keys(s, [0.24, 0, 0]));
      body.position.y = Math.sin(time * 0.8) * 0.06 * calm;
      wall.material.opacity = 0.45 * (1 - span(s, 1, 1.5));
      const zoom = span(s, 1.15, 1.85);
      return {
        at: [0, lerp(keys(s, [0, 2.2, 2.52]), SY, zoom), 0.2], az: 0, el: py * 4 * (1 - zoom),
        w: lerp(keys(s, portrait ? [5.6, 4.6, 4.6] : [7, 5, 5]), 0.35, zoom), h: lerp(keys(s, [9.6, 5.2, 5.2]), 0.35, zoom),
      };
    },
  };
}
