// Three hundred balls: a heap, a histogram, a bell curve, then a scatter plot with its line.
import { THREE, floor, glazed, matte, Swarm, Strand, keys, span, rng, lerp } from '../stage.js';

const N = 300, r = 0.17, W = 0.42;
function quantile(p) {
  // Acklam's approximation to the inverse normal.
  const a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239];
  const b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572];
  const c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
  const d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416];
  if (p > 0.97575) return -quantile(1 - p);
  if (p < 0.02425) { const q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
  const q = p - 0.5, t = q * q;
  return ((((((a[0] * t + a[1]) * t + a[2]) * t + a[3]) * t + a[4]) * t + a[5]) * q) / (((((b[0] * t + b[1]) * t + b[2]) * t + b[3]) * t + b[4]) * t + 1);
}

export default function statistics({ shade }) {
  const group = new THREE.Group(), rand = rng(21);
  const PER = 2.4; // columns per standard deviation
  const order = Array.from({ length: N }, (_, i) => i).sort(() => rand() - 0.5);
  const heights = {}, balls = Array.from({ length: N }, () => ({}));
  order.forEach((q, i) => {
    const z = quantile((q + 0.5) / N), bin = Math.round(z * PER), n = (heights[bin] = (heights[bin] ?? -1) + 1);
    const noise = quantile(0.02 + 0.96 * rand());
    Object.assign(balls[i], {
      z, inside: Math.abs(z) < 1,
      bin: [bin * W, r + Math.floor(n / 3) * r * 1.94, ((n % 3) - 1) * r * 2.05],
      heap: [(rand() - 0.5) * 9.4, r, (rand() - 0.5) * 5.2],
      sky: [(rand() - 0.5) * 9, 1 + rand() * 7.5, (rand() - 0.5) * 3],
      plot: [z * 1.55, 2.9 + z * 0.85 + noise * 0.62, (rand() - 0.5) * 0.5],
      spin: rand(),
    });
  });
  const mean = 0, plotted = balls.filter((_, i) => i % 1 === 0).map((b) => b.plot);
  const mx = plotted.reduce((s, p) => s + p[0], 0) / N, my = plotted.reduce((s, p) => s + p[1], 0) / N;
  const sxy = plotted.reduce((s, p) => s + (p[0] - mx) * (p[1] - my), 0), sxx = plotted.reduce((s, p) => s + (p[0] - mx) ** 2, 0), m = sxy / sxx;
  const navy = new THREE.Color('#23407c'), orange = new THREE.Color('#e4682c'), white = new THREE.Color('#f5f1e8');
  const swarm = new Swarm(new THREE.SphereGeometry(r, 22, 16), glazed('#ffffff'), N, balls.map(() => navy));
  const curve = new Strand(90, 0.06, matte('#14233f')), line = new Strand(1, 0.085, glazed('#e4682c')), ax = new Strand(1, 0.03, matte('#14233f')), ay = new Strand(1, 0.03, matte('#14233f'));
  const post = new Strand(1, 0.045, matte('#14233f')), posts = [new Strand(1, 0.03, matte('#14233f')), new Strand(1, 0.03, matte('#14233f'))];
  group.add(swarm.mesh, curve.mesh, line.mesh, ax.mesh, ay.mesh, post.mesh, ...posts.map((p) => p.mesh), floor(shade, 0, 0.45));
  const col = new THREE.Color();
  const bell = (x) => ((N / PER) * 0.39894 * Math.exp(-((x / W / PER) ** 2) / 2) / 3) * r * 1.94 + r * 1.6;
  const poses = [
    (i) => [...balls[i].sky, 0, 0, 0, 1],
    (i) => [...balls[i].heap, 0, 0, 0, 1],
    (i) => [...balls[i].bin, 0, 0, 0, 1],
    (i) => [...balls[i].bin, 0, 0, 0, 1],
    (i) => [...balls[i].plot, 0, 0, 0, 0.62],
  ];
  const sky = poses[0];
  return {
    group,
    steps: 5,
    update(s, { time, px, py, portrait }) {
      // While at the top of the page the balls drift; scrolling lets them land.
      poses[0] = (i) => { const p = sky(i); p[1] += Math.sin(time * 0.7 + balls[i].spin * 12) * 0.12; return p; };
      swarm.update(s, poses, { delay: (i, a) => (a === 1 ? (balls[i].bin[1] / 5) * 0.8 + balls[i].spin * 0.2 : balls[i].spin), stretch: 0.55, arc: (i, a) => (a === 1 ? 1.4 : a === 3 ? 0.4 : 0) });
      const paint = span(s, 2.2, 2.9) * (1 - span(s, 3.1, 3.8));
      balls.forEach((b, i) => swarm.mesh.setColorAt(i, col.copy(navy).lerp(b.inside ? orange : white, b.inside ? paint : paint * 0.9 )));
      swarm.mesh.instanceColor.needsUpdate = true;
      const out = 1 - span(s, 3, 3.3);
      curve.set((u) => { const x = lerp(-3.4, 3.4, u); return [x, bell(x), 0.62]; }, 0, span(s, 2.1, 2.8), out);
      post.set((u) => [mean, lerp(0, bell(0) + 0.7, u), 0.62], 0, span(s, 2.5, 3), out);
      posts.forEach((p, i) => p.set((u) => [(i ? 1 : -1) * W * PER, lerp(0, bell(W * PER) + 0.5, u), 0.62], 0, span(s, 2.6, 3), out));
      const t = span(s, 3.5, 4);
      line.set((u) => { const x = lerp(-4.4, 4.4, u); return [x, my + m * (x - mx), 0.42]; }, 0, t);
      ax.set((u) => [lerp(-4.8, 4.8, u), 0.03, 0], 0, t);
      ay.set((u) => [-4.8, lerp(0, 6, u), 0], 0, t);
      return {
        at: keys(s, [[0, 3.9, 0], [0, 0.2, 0], [0, 2.1, 0], [0, 2.2, 0], [0, 2.9, 0]]), az: keys(s, [-20, 18, -24, -8, 14]) + px * 9, el: keys(s, [8, 44, 16, 9, 8]) + py * 5,
        w: keys(s, portrait ? [9.4, 10.6, 8, 7.8, 10.4] : [11, 12, 10, 9.5, 11.5]), h: keys(s, [8.6, 7, 5.8, 6.7, 6.8]),
      };
    },
  };
}
