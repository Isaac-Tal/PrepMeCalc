// Turns the letters used by the 3D equations into outlines the browser can extrude.
import { readFileSync } from 'node:fs';
import opentype from 'opentype.js';

const ITALIC = 'abcxyn';
const ROMAN = '0123456789+−=±()';

const load = (style) => {
  const b = readFileSync(new URL(`../node_modules/@fontsource/stix-two-text/files/stix-two-text-latin-700-${style}.woff`, import.meta.url));
  return opentype.parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
};

export function glyphs() {
  const out = {};
  for (const [style, chars] of [['italic', ITALIC], ['normal', ROMAN]]) {
    const font = load(style), k = 1 / font.unitsPerEm;
    for (const ch of chars) {
      const g = font.charToGlyph(ch);
      if (!g.index) throw new Error(`The font has no ${ch}`);
      const r = (n) => (n === undefined ? n : +n.toFixed(4));
      out[ch] = {
        w: r(g.advanceWidth * k),
        d: g.getPath(0, 0, 1).commands.map((c) => [c.type, ...[c.x1, c.y1, c.x2, c.y2, c.x, c.y].filter((v) => v !== undefined).map((v, i) => r(i % 2 ? -v : v))]),
      };
    }
  }
  return out;
}
