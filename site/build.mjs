// Builds the site into dist/.
//   node build.mjs                      for a web server, at /
//   BASE=/PrepMeCalc/ node build.mjs    for a web server, under a folder
//   node build.mjs --single             one page that routes on the hash, with everything beside it
//   node build.mjs --serve              build, then serve on http://localhost:4173
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import * as esbuild from 'esbuild';
import { glyphs } from './tools/glyphs.mjs';
import { render, routes } from './src/pages.js';

const here = dirname(fileURLToPath(import.meta.url)), root = join(here, '..'), single = process.argv.includes('--single');
const base = single ? null : (process.env.BASE || '/').replace(/\/?$/, '/'), out = join(here, single ? 'dist-single' : 'dist');
const site = process.env.SITE_URL?.replace(/\/$/, '');

const catalog = JSON.parse(readFileSync(join(root, 'programs.json'), 'utf8')).programs.map((p) => ({
  name: p.name, file: p.filename.replace('.8xp', ''), description: p.description, category: p.category,
  size: p.fileSize, memory: p.calculatorMemory, exam: p.examNote ?? undefined, path: p.downloadPath.replace('programs/', ''),
}));

rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, 'assets'), { recursive: true });

const virtual = {
  name: 'virtual',
  setup(b) {
    b.onResolve({ filter: /^virtual:/ }, (a) => ({ path: a.path, namespace: 'virtual' }));
    b.onLoad({ filter: /.*/, namespace: 'virtual' }, (a) => ({ loader: 'json', contents: JSON.stringify(a.path === 'virtual:glyphs' ? glyphs() : catalog) }));
  },
};
const js = await esbuild.build({
  entryPoints: { main: join(here, 'src/main.js'), style: join(here, 'src/style.css') }, outdir: join(out, 'assets'), bundle: true, splitting: true, format: 'esm', minify: true, target: ['safari16', 'chrome110', 'firefox115'],
  entryNames: '[name]-[hash]', chunkNames: 'c-[hash]', assetNames: '[name]-[hash]', loader: { '.woff2': 'file' }, define: { __BASE__: JSON.stringify(base) }, plugins: [virtual], metafile: true, logLevel: 'info',
});
const files = Object.keys(js.metafile.outputs).map((f) => f.split('/').pop());
const pick = (re) => files.find((f) => re.test(f)), asset = (f) => `${base ?? './'}assets/${f}`;

// The programs themselves: one by one, and as a single file for packing ZIPs in the browser.
cpSync(join(root, 'programs'), join(out, 'programs'), { recursive: true });
writeFileSync(join(out, 'assets/programs.json'), JSON.stringify(Object.fromEntries(catalog.map((p) => [p.file, readFileSync(join(root, 'programs', p.path)).toString('base64')]))));
if (single) rmSync(join(out, 'programs'), { recursive: true });

const icon = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect x="5" y="1" width="22" height="30" rx="5" fill="#c23a2c"/><rect x="8" y="4.5" width="16" height="10" rx="1.5" fill="#f7f4ea"/><path d="M10 6.5c2 7 10 7 12 0" fill="none" stroke="#2446a0" stroke-width="1.8" stroke-linecap="round"/><g fill="#17202b"><rect x="8" y="17.5" width="4" height="3" rx="1"/><rect x="14" y="17.5" width="4" height="3" rx="1"/><rect x="20" y="17.5" width="4" height="3" rx="1"/><rect x="8" y="23" width="4" height="3" rx="1"/><rect x="14" y="23" width="4" height="3" rx="1"/></g><rect x="20" y="23" width="4" height="3" rx="1" fill="#f0b440"/></svg>`;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;');
for (const slug of routes()) {
  if (single && slug) continue;
  const p = render(slug, catalog, base);
  const share = site ? `<link rel="canonical" href="${site}${base}${slug && `${slug}/`}"><meta property="og:image" content="${site}${base}share.jpg"><meta name="twitter:card" content="summary_large_image">` : '';
  const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>${esc(single ? 'PrepMeCalc' : p.title)}</title>${single ? '<meta name="claude:search" content="The PrepMeCalc website: free TI-84 calculator programs with a 3D scrolling scene for each math section. Browse programs by topic, watch a recorded run on a calculator screen, and download them one by one or as a pack.">' : ''}
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="${esc(p.description)}">
<meta property="og:title" content="${esc(p.title)}"><meta property="og:description" content="${esc(p.description)}">${share}
<meta name="theme-color" content="${p.theme}"><link rel="icon" href="data:image/svg+xml,${encodeURIComponent(icon)}">
<link rel="preload" as="font" type="font/woff2" crossorigin href="${asset(pick(/^mona-sans.*woff2$/))}"><link rel="stylesheet" href="${asset(pick(/^style.*css$/))}"></head>
<body style="background:${p.theme}">${p.header}<main id="main">${p.main}</main><div class="veil" aria-hidden="true"></div>
<script type="module" src="${asset(pick(/^main.*js$/))}"></script></body></html>`;
  mkdirSync(join(out, slug), { recursive: true });
  writeFileSync(join(out, slug, 'index.html'), html);
  if (!slug && !single) writeFileSync(join(out, '404.html'), html);
}
if (!single) {
  cpSync(join(here, 'public'), out, { recursive: true });
  writeFileSync(join(out, '.nojekyll'), '');
  if (site) writeFileSync(join(out, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${routes().map((s) => `<url><loc>${site}${base}${s && `${s}/`}</loc></url>`).join('')}</urlset>`);
}
console.log(`Built ${routes().length} pages, ${catalog.length} programs into ${out}`);

if (process.argv.includes('--serve')) {
  const { createServer } = await import('node:http');
  const types = { html: 'text/html; charset=utf-8', js: 'text/javascript', css: 'text/css', json: 'application/json', woff2: 'font/woff2', jpg: 'image/jpeg' };
  createServer((q, r) => {
    let f = decodeURIComponent(new URL(q.url, 'http://x').pathname).replace(base, '/');
    if (f.includes('..')) return r.writeHead(400).end();
    if (f.endsWith('/')) f += 'index.html';
    try { const b = readFileSync(join(out, f)); r.writeHead(200, { 'content-type': types[f.split('.').pop()] ?? 'application/octet-stream' }).end(b); } catch { r.writeHead(404).end('Not found'); }
  }).listen(4173, () => console.log('http://localhost:4173' + base));
}
