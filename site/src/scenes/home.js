// The front page: into the calculator's screen, then past one sculpture from every section.
import { THREE, ease, clamp, lerp, span } from '../stage.js';
import { ROOMS, HOME } from '../rooms.js';
import calculator from './calculator.js';
import { makers } from './index.js';

// The moment of each scene to show here, and where it starts from as it arrives.
const POSE = { algebra: [5, 4], coordinate: [4, 3], geometry: [0, 0.55], trigonometry: [4, 3.4], statistics: [3, 2], probability: [2, 1], rates: [2, 1], sequences: [3, 2.2], advanced: [4, 3] };

export default function home(ctx) {
  const group = new THREE.Group(), calc = calculator({ ...ctx, shade: HOME.shade, dive: ROOMS[0].bg });
  group.add(calc.group);
  const built = [], origin = (i) => [(i % 2 ? 1 : -1) * 9, -17 * i, 0];
  const room = (i) => {
    if (!built[i]) {
      built[i] = makers[ROOMS[i].scene]({ ...ctx, shade: ROOMS[i].shade });
      built[i].group.position.set(...origin(i));
      group.add(built[i].group);
    }
    return built[i];
  };
  const c1 = new THREE.Color(), c2 = new THREE.Color();
  const mix = (a, b, t) => '#' + c1.set(a).lerp(c2.set(b), t).getHexString();
  const N = ROOMS.length, IN = 1.86;
  return {
    group,
    steps: N + 2,
    theme: HOME,
    wide: (s) => (s < IN ? 0 : 1 - span(s, 2, 2.6)),
    prepare: (i) => i < N && room(i),
    update(s, env, stage) {
      calc.group.visible = s < IN;
      if (s < IN) {
        built.forEach((b) => (b.group.visible = false));
        this.theme = { bg: s > 1.75 ? ROOMS[0].bg : HOME.bg, ink: s > 1.6 ? ROOMS[0].ink : HOME.ink };
        return stage.place(calc.update(s, env));
      }
      const q = Math.max(0, s - 2), i = Math.min(N - 1, Math.floor(q)), t = ease(q - i), j = Math.min(N - 1, i + 1);
      const arrive = s < 2 ? ease((s - IN) / (2 - IN)) : 1;
      const cam = (k, enter) => {
        const [to, from] = POSE[ROOMS[k].scene], r = room(k);
        r.group.visible = true;
        return stage.place(r.update(lerp(from, to, enter), env), origin(k));
      };
      built.forEach((b, k) => (b.group.visible = false));
      const a = cam(i, i === 0 ? arrive : 1);
      this.theme = { bg: ROOMS[i].bg, ink: ROOMS[i].ink };
      if (i === 0 && arrive < 1) a.pos.lerp(a.at, -1.2 * (1 - arrive));
      if (t > 0 && j !== i) {
        const b = cam(j, span(q - i, 0.35, 1));
        // Swing out a little on the way down, so the two sculptures pass at different depths.
        const pull = Math.sin(t * Math.PI) * 0.55;
        a.pos.lerp(b.pos, t);
        a.at.lerp(b.at, t);
        a.up.lerp(b.up, t).normalize();
        a.pos.lerp(a.at, -pull);
        built[i].group.visible = t < 0.86;
        built[j].group.visible = t > 0.12;
        this.theme = { bg: mix(ROOMS[i].bg, ROOMS[j].bg, span(t, 0.2, 0.8)), ink: t < 0.5 ? ROOMS[i].ink : ROOMS[j].ink };
      }
      return a;
    },
  };
}
