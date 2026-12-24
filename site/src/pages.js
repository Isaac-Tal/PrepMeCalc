// Every page as HTML. The build writes these to files; the browser uses the same code to move between pages.
import { ROOMS, HOME, bySlug } from './rooms.js';

export const REPO = 'https://github.com/Isaac-Tal/PrepMeCalc';
const RAM = 154000;
// Links are written as #/section and turned into real addresses for wherever the site is served from.
// On a web server the download links point at the site's own copies of the files.
const localize = (html, base) => (base === null ? html : html.replace(/href="[^"]*" data-file="([^"]+)"/g, (_, f) => `href="${base}programs/${f}" data-file="${f}"`)).replace(/href="#\/([\w-]*)" data-to="[\w-]*"(?: data-hash="(\w+)")?/g, (m, slug, hash) => {
  const to = base === null ? `#${hash || slug || 'home'}` : base + (slug && `${slug}/`) + (hash ? `#${hash}` : '');
  return m.replace(/href="[^"]*"/, `href="${to}"`);
});
const num = (n) => n.toLocaleString('en-US');
const vars = (r) => `--bg:${r.bg};--ink:${r.ink}`;

export function routes() {
  return ['', ...ROOMS.map((r) => r.slug)];
}

function header() {
  return `<header class="top"><a class="mark" href="#/" data-to="">PrepMeCalc</a>
  <nav aria-label="Site"><button class="menu-open" aria-expanded="false" aria-controls="menu">Sections</button><a href="#/" data-to="" data-hash="install">Install</a></nav></header>
  <div class="menu" id="menu" hidden><button class="menu-close" aria-label="Close sections">Close</button><ul>${ROOMS.map((r) => `<li style="${vars(r)}"><a href="#/${r.slug}" data-to="${r.slug}"><span>${r.name}</span><small>${r.home}</small></a></li>`).join('')}</ul></div>
  <aside class="tray" aria-label="Your pack" hidden><div class="tray-info"><strong class="tray-count"></strong><span class="tray-size"></span></div>
  <div class="gauge" aria-hidden="true"><i></i></div><div class="tray-act"><button class="tray-clear">Empty</button><button class="solid tray-get">Download ZIP</button></div></aside>
  <p class="toast" role="status"></p>`;
}

function footer() {
  return `<footer class="foot" style="--bg:#17202b;--ink:#e6ebe0"><p class="foot-mark">PrepMeCalc</p><div><p>Made by Isaac Tal, alongside PrepMeSAT and PrepMeACT. Free and open source under the MIT license.</p>
  <p><a href="${REPO}">Source code on GitHub</a></p><p><a href="${REPO}/issues">Report a wrong answer</a></p></div>
  <p class="fine">Not affiliated with or endorsed by Texas Instruments, College Board or ACT. SAT is a trademark of College Board. TI-84 Plus is a trademark of Texas Instruments.</p></footer>`;
}

const link = (slug, label, cls = '') => `<a class="${cls}" href="#/${slug}" data-to="${slug}">${label}</a>`;
// `fit` is the width of the longest line at 1em, so a title can be sized to fill the page before any script runs.
const title = (lines, fit) => `<h1 class="title" data-lines="${lines.length}" style="--fit:${fit}">${lines.map((l) => `<span>${l}</span>`).join(' ')}</h1>`;

function home(catalog) {
  const count = (r) => catalog.filter((p) => p.category === r.category).length;
  const all = catalog.filter((p) => p.category !== 'Launchers');
  return `<section class="story" data-scene="home" style="${vars(HOME)}"><div class="stick">
    <div class="hero">${title(['PrepMeCalc'], HOME.fit)}</div><div class="view"></div>
    <div class="cap lead" data-i="0"><p>Ninety free math programs for the TI-84 you already own.</p><p class="acts"><a class="solid" href="#programs">Find a program</a><button data-zip="all">Download all 90</button></p></div>
    <div class="cap high" data-i="1"><h2>Type three numbers</h2><p>QUAD gives you the decimals, the exact roots and the vertex. Every program works like this: it asks, you type, it answers.</p></div>
    ${ROOMS.map((r, i) => `<div class="cap room" data-i="${i + 2}"><h2>${r.name}</h2><p>${r.home}</p><p class="acts">${link(r.slug, `See ${count(r)} programs`, 'solid')}</p></div>`).join('')}
  </div></section>
  <section class="find" id="programs" style="${vars(HOME)}" data-room><div class="wrap"><h2>Find a program</h2>
    <label class="search"><span>Search by topic or name</span><input id="q" type="search" autocomplete="off" placeholder="slope, half-life, z-score"></label>
    <p class="none" hidden>Nothing matches that. Try a shorter word, or open a section from the top of the page.</p>
    ${ROOMS.map((r) => `<div class="group" style="--dot:${r.bg}"><h3>${link(r.slug, r.name)}</h3><ul>${all.filter((p) => p.category === r.category).map((p) => `<li data-find="${`${p.name} ${p.file} ${p.description} ${r.name}`.toLowerCase()}"><a href="#/${r.slug}" data-to="${r.slug}" data-hash="${p.file}"><b>${p.name}</b><span>${p.description}</span></a><button class="add" data-add="${p.file}" aria-pressed="false" aria-label="Add ${p.name} to your pack"></button></li>`).join('')}</ul></div>`).join('')}
  </div></section>
  <section class="install" id="install" style="--bg:#c23a2c;--ink:#fdf3e4" data-room><div class="wrap"><h2>Put it on your calculator</h2>
    <p class="big">You need a Windows or Mac computer and the USB cable that came with your calculator. A phone can't do the transfer.</p>
    <ol><li><h3>Get TI Connect CE</h3><p>It is free from <a href="https://education.ti.com/en/products/computer-software/ti-connect-ce-sw">Texas Instruments</a>.</p></li>
    <li><h3>Send the files</h3><p>Plug in, turn the calculator on, and drag the <code>.8xp</code> files into Calculator Explorer. If you downloaded a ZIP, extract it first. Choose RAM if it asks.</p></li>
    <li><h3>Press <kbd>PRGM</kbd></h3><p>Pick a program and press <kbd>ENTER</kbd> twice. Use the <kbd>(−)</kbd> key for negative numbers.</p></li></ol>
    <p>Works on the TI-84 Plus CE and CE Python. Most programs also run on the TI-84 Plus and Silver Edition. The TI-84 Evo is not supported. <a href="${REPO}/blob/main/docs/INSTALL.md">Full guide and troubleshooting</a></p></div></section>
  <section class="exam" id="exam" style="--bg:#17202b;--ink:#e6ebe0" data-room><div class="wrap"><h2>Delete them before test day</h2>
    <div><p class="big">These are for learning and practice. None of them is approved for the SAT, the ACT or any other exam.</p>
    <p>The SAT makes you remove programs with algebra functionality. The ACT makes you remove programs with computer algebra functionality. The safe choice is to delete every one. Archiving a program does not remove it.</p>
    <p>Rules change, so read the current page: <a href="https://satsuite.collegeboard.org/sat/what-to-bring-do/calculator-policy">SAT calculator policy</a>, <a href="https://www.act.org/calculator-policy">ACT calculator policy</a>.</p>
    <p>The math in every program is checked by automated tests. They have not been tried on a physical calculator yet.</p></div></div></section>`;
}

function room(r, catalog) {
  const list = catalog.filter((p) => p.category === r.category), n = ROOMS.indexOf(r), next = ROOMS[(n + 1) % ROOMS.length];
  const launcher = catalog.find((p) => p.file === r.launcher), bytes = list.reduce((s, p) => s + p.memory, launcher.memory);
  return `<section class="story" data-scene="${r.scene}" style="${vars(r)}"><div class="stick">
    <div class="hero">${title(r.lines, r.fit)}</div><div class="view"></div>
    <div class="cap lead" data-i="0"><p>${r.intro}</p><p class="acts"><a class="solid" href="#list">Go to the programs</a></p></div>
    ${r.steps.map((s, i) => `<div class="cap" data-i="${i + 1}"><h2>${s.h}</h2><p>${s.p}</p>${s.prog ? `<p class="acts"><a href="#${s.prog}">${catalog.find((p) => p.file === s.prog).name}</a></p>` : ''}</div>`).join('')}
    <p class="readout" aria-hidden="true"></p>
  </div></section>
  <section class="shelf" id="list" style="${vars(r)}" data-room><div class="wrap">
    <div class="shelf-head"><h2>${list.length} programs</h2><p><button class="solid" data-zip="${r.slug}">Download all as ZIP</button><span>With the ${r.launcher} menu that opens them. ${num(bytes)} bytes, ${Math.round((bytes / RAM) * 100)}% of a TI-84 Plus CE.</span></p></div>
    <div class="bench"><div class="device"><div class="bezel"><canvas width="960" height="720" role="img" aria-label="Calculator screen"></canvas></div><p class="device-name"><b></b><span>A recorded run of the real program in our test interpreter</span></p></div>
    <ul class="progs">${list.map((p) => `<li class="prog" id="${p.file}"><h3>${p.name}</h3><code>${p.file}</code><p>${p.description}</p>${p.exam ? `<p class="care">Exam rules: ${p.exam[0].toLowerCase() + p.exam.slice(1)}.</p>` : ''}
      <p class="acts"><a class="get" href="${REPO}/raw/main/programs/${p.path}" data-file="${p.path}" download>Download<small>${num(p.size)} bytes</small></a><button class="add" data-add="${p.file}" aria-pressed="false"><span>Add to pack</span></button><a class="src" href="${REPO}/blob/main/src/${p.path.replace('.8xp', '.bas')}">Source</a></p></li>`).join('')}</ul></div>
    <p class="note">For practice, not for test day. <a href="#/" data-to="" data-hash="exam">Read the exam rules</a></p>
  </div></section>
  <section class="next" style="${vars(next)}" data-room><a href="#/${next.slug}" data-to="${next.slug}"><small>Next section</small><span>${next.name}</span></a></section>`;
}

export function render(slug, catalog, base = null) {
  const r = bySlug[slug];
  const main = r ? room(r, catalog) : home(catalog);
  return {
    title: r ? `${r.name}: TI-84 programs | PrepMeCalc` : 'PrepMeCalc: 90 free TI-84 programs for math, SAT and ACT practice',
    description: r ? `${r.home} Free TI-84 Plus CE programs: ${catalog.filter((p) => p.category === r.category).map((p) => p.name).join(', ')}.` : 'Ninety free, open-source TI-84 Plus CE programs for algebra, geometry, trigonometry, statistics and more. Download one, a section, or all of them.',
    theme: r ? r.bg : HOME.bg,
    header: localize(header(), base),
    main: localize(main + footer(), base),
  };
}
