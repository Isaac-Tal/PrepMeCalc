// Ten-dollar coins: simple interest, compound interest, and half-life.
import { THREE, floor, metal, Swarm, keys, rng, span, clamp, lerp, ease } from '../stage.js';

const R = 0.4, H = 0.072, YEARS = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30], GAP = 0.94;
const simple = YEARS.map((y) => 10 + 0.8 * y), compound = YEARS.map((y) => 10 * 1.08 ** y);
function coin() {
  const rim = 0.012, pts = [[0, -H / 2 + 0.008], [R * 0.8, -H / 2 + 0.008], [R * 0.84, -H / 2], [R - rim, -H / 2], [R, -H / 2 + rim], [R, H / 2 - rim], [R - rim, H / 2], [R * 0.84, H / 2], [R * 0.8, H / 2 - 0.008], [0, H / 2 - 0.008]];
  return new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(...p)), 40);
}
export default function rates({ shade }) {
  const group = new THREE.Group(), rand = rng(4), coins = [];
  const stacks = (list, row) => list.forEach((v, c) => { for (let i = 0; i < Math.round(v); i++) coins.push({ row, c, i, k: rand(), j: [(rand() - 0.5) * 0.05, (rand() - 0.5) * 0.05], t: rand() * 6 }); });
  stacks(simple, 0);
  stacks(compound, 1);
  const N = coins.length, brass = new THREE.Color('#dba63c'), copper = new THREE.Color('#c96f4a');
  const swarm = new Swarm(coin(), metal('#ffffff'), N, coins.map((c) => (c.row ? brass : copper)));
  group.add(swarm.mesh, floor(shade, 0, 0.5));
  // Seven stacks of 64, 32, ... 1 borrow the first 127 brass coins.
  let b = 0;
  const halves = [64, 32, 16, 8, 4, 2, 1].flatMap((n, c) => Array.from({ length: n }, (_, i) => [c, i]));
  coins.forEach((c) => { if (c.row && b < halves.length) c.half = halves[b++]; });
  const lie = (x, i, c, z) => [x + c.j[0], H / 2 + i * H, z + c.j[1], 0, c.t, 0, 1];
  const X = (c) => (c.c - 5) * GAP;
  let sNow = 0;
  const start = (n, time) => {
    const c = coins[n];
    if (c.row === 1 && c.c === 0) return [0 + c.j[0], H / 2 + c.i * H * 1.0, c.j[1], 0, c.t, 0, 1.0];
    // The rest wait above, turning slowly.
    const a = n * 2.39996, r = 1.3 + Math.sqrt(n / N) * 3.1;
    return [Math.cos(a + time * 0.05) * r, 1.6 + c.k * 5.2 + Math.sin(time * 0.6 + c.t) * 0.1, Math.sin(a + time * 0.05) * r * 0.5, c.t + time * 0.3, c.t * 2, time * 0.2 + c.k * 5, n % 6 ? 0 : 1.15];
  };
  const hide = (c, x, z) => [x, 0, z, 0, 0, 0, 0];
  return {
    group,
    steps: 4,
    readoutOn: (s) => s > 0.6 && s < 2.4,
    readout: () => (sNow < 1.5 ? 'Year 30: <b>$340</b>' : 'Year 30: $340 simple, <b>$1,006</b> compound'),
    update(s, { time, px, py, portrait }) {
      sNow = s;
      swarm.update(s, [
        (n) => start(n, time),
        (n) => { const c = coins[n]; return c.row ? hide(c, X(c), -0.2) : lie(X(c), c.i, c, 0); },
        (n) => { const c = coins[n]; return lie(X(c), c.i, c, c.row ? -0.55 : 0.55); },
        (n) => { const c = coins[n]; return c.half ? lie((c.half[0] - 3) * 1.25, c.half[1], c, 0) : hide(c, X(c), c.row ? -0.6 : 0.6); },
      ], { delay: (n, a) => (a === 2 ? coins[n].k : clamp((coins[n].c * 0.6 + coins[n].i / 25) / 10)), stretch: 0.6, arc: (n, a) => (a === 2 ? 0.8 : 0.3) });
      return {
        at: keys(s, [[0, 3, 0], [0, 1.1, 0], [0, 3.3, 0], [0, 2.1, 0]]), az: keys(s, [-18, 16, -26, 12]) + px * 9, el: keys(s, [10, 16, 12, 14]) + py * 5,
        w: keys(s, portrait ? [8, 11, 11.4, 9] : [10, 12, 13, 11]), h: keys(s, [7.6, 4.4, 8.6, 6]),
      };
    },
  };
}
