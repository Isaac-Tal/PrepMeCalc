// A 5x7 pixel face for the calculator screens. Each glyph is five columns, lowest bit at the top.
const G = {
  ' ': '0000000000', '!': '00005F0000', '"': '0007000700', '%': '2313086462', "'": '0005030000', '(': '001C224100', ')': '0041221C00',
  '*': '14083E0814', '+': '08083E0808', ',': '0050300000', '-': '0808080808', '.': '0060600000', '/': '2010080402',
  0: '3E5149453E', 1: '00427F4000', 2: '4261514946', 3: '2141454B31', 4: '1814127F10', 5: '2745454539', 6: '3C4A494930', 7: '0171090503', 8: '3649494936', 9: '064949291E',
  ':': '0036360000', '<': '0814224100', '=': '1414141414', '>': '0041221408', '?': '0201510906',
  A: '7E1111117E', B: '7F49494936', C: '3E41414122', D: '7F4141221C', E: '7F49494941', F: '7F09090901', G: '3E4149497A', H: '7F0808087F', I: '00417F4100',
  J: '2040413F01', K: '7F08142241', L: '7F40404040', M: '7F020C027F', N: '7F0408107F', O: '3E4141413E', P: '7F09090906', Q: '3E4151215E', R: '7F09192946',
  S: '4649494931', T: '01017F0101', U: '3F4040403F', V: '1F2040201F', W: '3F4038403F', X: '6314081463', Y: '0708700807', Z: '6151494543',
  '[': '007F414100', ']': '0041417F00', '^': '0402010204', '{': '0008364100', '}': '0041360800',
  a: '2054545478', c: '3844444420', e: '3854545418', g: '0C5252523E', i: '00447D4000', l: '00417F4000', n: '7C08040478', o: '3844444438', r: '7C08040408', s: '4854545420', t: '043F444020',
  '²': '0019151200', 'π': '443C047C44', '…': '4000400040', '⁻': '0004040400', '₁': '0048784000', '→': '08082A1C08', '√': '1020403F01',
  '≤': '444A4A5151', '≥': '51514A4A44', 'θ': '3E4949493E', '°': '0002050200',
};
G['𝑖'] = G.i;
G['𝑒'] = G.e;

const cache = {};
function columns(ch) {
  return (cache[ch] ??= (G[ch] ?? G['?']).match(/../g).map((h) => parseInt(h, 16)));
}

// The colour calculator's home screen: 26 characters by 10 lines, under a grey status bar.
export const SCREEN = { w: 320, h: 240, cols: 26, rows: 10 };
const CELL_W = 12, CELL_H = 20, LEFT = 4, TOP = 32;

export function drawText(g, text, x, y, color, px = 2) {
  g.fillStyle = color;
  let cx = x;
  for (const ch of text) {
    columns(ch).forEach((bits, c) => {
      for (let r = 0; r < 7; r++) if (bits & (1 << r)) g.fillRect(cx + c * px, y + r * px, px, px);
    });
    cx += 6 * px;
  }
}

// state: { lines, menu (0-based picked option or -1), cursor: [col,row]|null, more: bool }
export function drawScreen(g, state) {
  g.fillStyle = '#fdfdfb';
  g.fillRect(0, 0, SCREEN.w, SCREEN.h);
  g.fillStyle = '#5b6067';
  g.fillRect(0, 0, SCREEN.w, 26);
  drawText(g, 'NORMAL FLOAT AUTO REAL RADIAN', 8, 9, '#ffffff', 1);
  g.fillStyle = '#2f9e54';
  if (state.more) g.fillRect(302, 8, 10, 10);
  const row = (i) => TOP + i * CELL_H;
  state.lines.forEach((line, i) => {
    if (i >= SCREEN.rows) return;
    if (state.menu !== undefined) {
      if (i === 0) {
        g.fillStyle = '#15181c';
        g.fillRect(LEFT - 2, row(0) - 3, [...line].length * CELL_W + 4, CELL_H);
        drawText(g, line, LEFT, row(0), '#ffffff');
      } else {
        const picked = i - 1 === state.menu;
        if (picked) {
          g.fillStyle = '#15181c';
          g.fillRect(LEFT - 2, row(i) - 3, 2 * CELL_W + 1, CELL_H);
        }
        drawText(g, `${i}:`, LEFT, row(i), picked ? '#ffffff' : '#15181c');
        drawText(g, line, LEFT + 2 * CELL_W, row(i), '#15181c');
      }
    } else drawText(g, line, LEFT, row(i), '#15181c');
  });
  if (state.cursor) {
    g.fillStyle = '#15181c';
    g.fillRect(LEFT + state.cursor[0] * CELL_W, row(state.cursor[1]) - 1, 10, 16);
  }
}

// Long inputs wrap at 26 characters, as they do on the calculator.
function wrap(lines) {
  return lines.flatMap((l) => {
    const c = [...l];
    if (c.length <= SCREEN.cols) return [l];
    const out = [];
    for (let i = 0; i < c.length; i += SCREEN.cols) out.push(c.slice(i, i + SCREEN.cols).join(''));
    return out;
  });
}

// Turns a recorded run into a list of [screen state, seconds to hold it].
export function timeline(frames) {
  const out = [];
  frames.forEach((f, n) => {
    if (f.k === 'menu') {
      out.push([{ lines: f.s, menu: 0 }, 0.7]);
      for (let i = 1; i < f.t; i++) out.push([{ lines: f.s, menu: i }, 0.13]);
      out.push([{ lines: f.s, menu: f.t - 1 }, 0.6]);
    } else if (f.k === 'ask') {
      const typed = [...f.t];
      for (let i = 0; i <= typed.length; i++) {
        const lines = wrap([...f.s.slice(0, -1), f.s.at(-1) + typed.slice(0, i).join('')]);
        const last = [...lines.at(-1)].length;
        out.push([{ lines, cursor: last < SCREEN.cols ? [last, lines.length - 1] : null }, i === 0 ? 0.45 : i === typed.length ? 0.4 : 0.14]);
      }
    } else out.push([{ lines: f.s, more: n < frames.length - 1 }, 1.6 + f.s.length * 0.28]);
  });
  return out;
}
