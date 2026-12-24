import CATALOG from 'virtual:catalog';
import DEMOS from '../data/demos.json';
import { render } from './pages.js';
import { ROOMS, bySlug } from './rooms.js';
import { drawScreen, timeline, SCREEN } from './pixelfont.js';
import { zip } from './zip.js';

const BASE = __BASE__; // where the site lives, or null when it is one page that routes on the hash
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => ((x = clamp((x - a) / (b - a))), x * x * (3 - 2 * x));

// --- addresses ---
const isFile = (id) => CATALOG.some((p) => p.file === id);
function here() {
  const hash = decodeURIComponent(location.hash.slice(1));
  if (BASE !== null) return { slug: location.pathname.slice(BASE.length).replace(/\/$|\/?index\.html$/g, ''), hash };
  if (['', 'home', 'programs', 'install', 'exam'].includes(hash)) return { slug: '', hash: hash === 'home' ? '' : hash };
  if (hash in bySlug) return { slug: hash, hash: '' };
  if (isFile(hash)) return { slug: ROOMS.find((r) => r.category === CATALOG.find((p) => p.file === hash).category)?.slug ?? '', hash };
  return { slug: page ?? '', hash };
}
const url = (slug, hash = '') => (BASE !== null ? BASE + (slug ? slug + '/' : '') + (hash ? '#' + hash : '') : '#' + (hash || slug || 'home'));

// --- the pack ---
let pack = new Set();
try { pack = new Set(JSON.parse(localStorage.getItem('pack') ?? '[]').filter(isFile)); } catch {}
function savePack() {
  try { localStorage.setItem('pack', JSON.stringify([...pack])); } catch {}
  const items = CATALOG.filter((p) => pack.has(p.file)), bytes = items.reduce((s, p) => s + p.memory, 0), tray = $('.tray');
  tray.hidden = !pack.size;
  document.body.classList.toggle('has-tray', pack.size > 0);
  $('.tray-count').textContent = `${pack.size} ${pack.size === 1 ? 'program' : 'programs'}`;
  $('.tray-size').textContent = `${bytes.toLocaleString('en-US')} of about 154,000 bytes`;
  $('.gauge i').style.width = `${Math.max(1, (bytes / 154000) * 100)}%`;
  $$('.add').forEach((b) => {
    const on = pack.has(b.dataset.add);
    b.setAttribute('aria-pressed', on);
    const t = $('span', b);
    if (t) t.textContent = on ? 'In your pack' : 'Add to pack';
  });
}
let toastTimer;
function toast(text) {
  const t = $('.toast');
  t.textContent = text;
  t.classList.add('on');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove('on'), 3800);
}

// --- downloads ---
let bytesReady;
const allBytes = () => (bytesReady ??= fetch((BASE ?? './') + 'assets/programs.json').then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch((e) => { bytesReady = null; throw e; }));
const decode = (b64) => Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
async function save(name, blob) {
  if (BASE === null) {
    const api = await window.claude?.use('downloads');
    if (!api) throw new Error('unavailable');
    return api.save({ filename: name, data: blob });
  }
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 60000);
}
const HOWTO = `PrepMeCalc: free TI-84 Plus CE programs by Isaac Tal (MIT license)

1. Install TI Connect CE from education.ti.com on a Windows or Mac computer.
2. Connect the calculator with its USB cable and turn it on.
3. In Calculator Explorer, drag these .8xp files onto the calculator and send them. Choose RAM.
4. On the calculator press PRGM, pick a program, and press ENTER twice.

Programs must be in RAM, not archived, to run from a menu.
These are for practice. Delete them before an official SAT or ACT.
`;
async function getZip(name, items, button) {
  button.disabled = true;
  try {
    const data = await allBytes(), files = items.map((p) => ({ name: `${p.file}.8xp`, data: decode(data[p.file]) }));
    files.push({ name: 'README.txt', data: new TextEncoder().encode(HOWTO) });
    await save(name, zip(files));
    toast(`${items.length} ${items.length === 1 ? 'file' : 'files'} packed into ${name}`);
  } catch (e) {
    console.error(e);
    toast('The download did not start. Check your connection and try again.');
  }
  button.disabled = false;
}

// --- 3D ---
let stage, scene, engine, view = { s: 0, raw: 0, px: 0, py: 0 }, target = { px: 0, py: 0 };
const canvas = document.createElement('canvas');
canvas.setAttribute('aria-hidden', 'true');
async function boot3d() {
  engine ??= import('./world.js').catch((e) => { console.error(e); return null; });
  return engine;
}

let pace = 0.016, slow = 0;
let page = null, story, caps = [], sections = [], player, token = 0, clock = 0, last = 0;

function measure() {
  if (!story || !stage) return;
  const box = $('.stick', story);
  stage.resize(box.clientWidth, box.clientHeight);
}
function progress() {
  const len = story.offsetHeight - $('.stick', story).offsetHeight;
  return clamp((scrollY - story.offsetTop) / len) * (caps.length - 1);
}
// Dwell on each step, then move.
const settle = (raw) => { const i = Math.floor(raw); return i + smooth(0.24, 0.86, raw - i); };

function regions(s) {
  const p = stage.portrait, h = clamp(s), k = (a, b) => a + (b - a) * smooth(0, 1, h);
  const hero = page === '' ? (p ? [0.04, 0.17, 0.92, 0.55] : [0.4, 0.19, 0.56, 0.78]) : p ? (caps.lines > 1 ? [0.03, 0.34, 0.94, 0.42] : [0.03, 0.26, 0.94, 0.46]) : caps.lines > 1 ? [0.5, 0.42, 0.47, 0.54] : [0.36, 0.33, 0.6, 0.62];
  const wide = scene.wide?.(s) ?? 0, side = [0.4, 0.11, 0.56, 0.78], over = [0.1, 0.12, 0.84, 0.5]; // beside the words, or above them
  const low = page === '' ? clamp(2 - 2 * Math.abs(s - 1)) : 0; // on a phone, the second beat has its words on top
  const step = p ? [0.04, 0.15 + low * 0.24, 0.92, 0.46] : side.map((v, i) => v + (over[i] - v) * wide);
  const [x, y, w, hh] = hero.map((v, i) => k(v, step[i]));
  return { x, y, w, h: hh };
}

function frame(now) {
  requestAnimationFrame(frame);
  const dt = Math.min(0.05, (now - last) / 1000);
  last = now;
  if (!document.hidden) {
    draw(dt);
    // A device that can't keep up gets fewer pixels before it gets fewer frames.
    if (stage && scene && dt > 0) {
      pace += (dt - pace) * 0.04;
      if (pace > 0.028 && ++slow > 50 && stage.sharp > 1) { stage.sharp = Math.max(1, stage.sharp - 0.35); slow = 0; measure(); }
    }
  }
  player?.tick(dt);
}
function draw(dt) {
  if (!story) return;
  const raw = progress(), box = story.getBoundingClientRect(), seen = box.bottom > 0 && box.top < innerHeight;
  const k = calm.matches ? 1 : 1 - Math.exp(-dt * 7);
  view.raw += (raw - view.raw) * k;
  if (Math.abs(raw - view.raw) < 1e-4) view.raw = raw;
  if (!calm.matches) clock += dt;
  for (const v of ['px', 'py']) view[v] += (target[v] - view[v]) * (1 - Math.exp(-dt * 3));
  if (!seen) return;
  const s = (view.s = settle(view.raw));
  caps.forEach((c, i) => {
    const d = view.raw - i, o = i === 0 ? 1 - smooth(0.12, 0.34, d) : i === caps.length - 1 ? smooth(-0.36, -0.16, d) : smooth(-0.36, -0.16, d) * (1 - smooth(0.22, 0.42, d));
    if (c.o === o) return;
    c.o = o;
    c.el.style.opacity = o;
    c.el.style.visibility = o < 0.01 ? 'hidden' : 'visible';
    c.el.style.transform = calm.matches ? '' : `translate3d(0,${(d < 0 ? 1 - o : o - 1) * 26}px,0)`;
  });
  const hero = $('.hero', story), ho = 1 - smooth(0.1, 0.42, view.raw);
  hero.style.opacity = ho;
  hero.style.transform = calm.matches ? '' : `translate3d(0,${view.raw * -34}vh,0)`;
  if (!stage || !scene) return;
  stage.frame(regions(s));
  const env = { time: clock, px: view.px, py: view.py, portrait: stage.portrait };
  const cam = scene.update(s, env, stage);
  stage.look(cam.pos ? cam : stage.place(cam));
  stage.render();
  if (scene.theme) {
    story.style.setProperty('--bg', scene.theme.bg);
    story.style.setProperty('--ink', scene.theme.ink);
  }
  const ro = $('.readout', story);
  if (ro) {
    const on = scene.readout && (!scene.readoutOn || scene.readoutOn(s));
    ro.style.opacity = on ? 1 : 0;
    if (on) { const h = scene.readout(); if (h !== ro.last) ro.innerHTML = ro.last = h; }
  }
  tint();
}
// The bar at the top takes the ink of whatever is under it.
function tint() {
  const under = sections.find((s) => { const b = s.getBoundingClientRect(); return b.top <= 36 && b.bottom > 36; });
  if (!under) return;
  const cs = under.style, bar = under !== story, ink = cs.getPropertyValue('--ink'), bg = cs.getPropertyValue('--bg'), top = $('.top');
  if (top.bar !== bar) top.classList.toggle('bar', (top.bar = bar));
  if (top.ink !== ink) { top.ink = ink; top.style.color = ink; }
  if (top.bg !== bg) { top.bg = bg; $('meta[name=theme-color]').content = bg; document.body.style.backgroundColor = bg; top.style.setProperty('--under', bg); }
}

// --- the calculator screen beside each list ---
function makePlayer(root) {
  const cv = $('.device canvas', root), name = $('.device-name b', root), rows = $$('.prog', root), g = cv.getContext('2d');
  let run = [], i = 0, left = 0, current = null, on = false;
  const paint = () => { g.setTransform(cv.width / SCREEN.w, 0, 0, cv.height / SCREEN.h, 0, 0); drawScreen(g, run[i][0]); };
  const play = (li) => {
    if (!li || li === current) return;
    current?.classList.remove('live');
    current = li;
    li.classList.add('live');
    name.textContent = `prgm${li.id}`;
    cv.setAttribute('aria-label', `${$('h3', li).textContent} running on a calculator screen`);
    run = timeline(DEMOS[li.id]);
    // Without motion, show the first page of results and leave it there.
    i = calm.matches ? Math.max(0, DEMOS[li.id].length && run.findIndex((r) => !r[0].cursor && r[0].menu === undefined)) : 0;
    left = run[i][1];
    paint();
  };
  const pick = () => {
    const box = $('.progs', root).getBoundingClientRect();
    on = box.bottom > 0 && box.top < innerHeight;
    if (!on) return;
    const line = readingLine();
    let best = rows[0], d = Infinity;
    for (const r of rows) { const b = r.getBoundingClientRect(), m = Math.abs((b.top + b.bottom) / 2 - line); if (m < d) { d = m; best = r; } }
    play(best);
  };
  let hover = 0;
  rows.forEach((r) => { r.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { hover = performance.now(); play(r); } }); r.addEventListener('focusin', () => play(r)); });
  play(rows[0]);
  return {
    scroll: () => { if (performance.now() - hover > 400) pick(); },
    tick(dt) {
      if (!on || calm.matches) return;
      left -= dt;
      if (left > 0) return;
      i = (i + 1) % run.length;
      left = run[i][1];
      paint();
    },
  };
}

// --- pages ---
async function mount(slug, hash) {
  const mine = ++token;
  page = slug;
  story = $('.story');
  sections = [story, ...$$('[data-room]'), $('.foot')];
  caps = $$('.cap', story).sort((a, b) => a.dataset.i - b.dataset.i).map((el) => ({ el, o: -1 }));
  caps.lines = +$('.title', story).dataset.lines;
  story.style.setProperty('--steps', caps.length - 1);
  player = $('.device') ? makePlayer($('.shelf')) : null;
  savePack();
  view.raw = view.s = 0;
  jump(hash);
  view.raw = progress();
  if (stage && scene) { stage.scene.remove(scene.group); scene = null; }
  $('.view', story).append(canvas);
  draw(0);
  const world = await boot3d();
  if (mine !== token || !world) return;
  try {
    stage ??= new world.Stage(canvas);
  } catch (e) {
    // No WebGL: the words and the downloads still work.
    console.error(e);
    return;
  }
  await document.fonts.ready;
  if (mine !== token) return;
  measure();
  scene = world.makers[story.dataset.scene]({ shade: bySlug[slug]?.shade, demos: DEMOS });
  stage.scene.add(scene.group);
  canvas.classList.add('on');
  // On the front page, build the rooms ahead of the scroll while nothing else is happening.
  if (scene.prepare) ROOMS.forEach((_, i) => setTimeout(() => mine === token && scene?.prepare?.(i), 700 + i * 260));
}
// The height on screen where a program in the list counts as the current one.
const readingLine = () => innerHeight * (innerWidth < 900 ? 0.62 : 0.45);
function jump(hash) {
  const el = hash ? document.getElementById(hash) : null;
  if (el?.classList.contains('prog')) {
    const b = el.getBoundingClientRect();
    scrollBy({ top: (b.top + b.bottom) / 2 - readingLine(), behavior: 'instant' });
  } else if (el) el.scrollIntoView({ block: 'start', behavior: 'instant' });
  else scrollTo({ top: 0, behavior: 'instant' });
}
async function go(slug, hash = '', push = true) {
  closeMenu();
  if (slug === page) {
    if (push) history.pushState(null, '', url(slug, hash));
    return jump(hash);
  }
  const veil = $('.veil'), r = render(slug, CATALOG, BASE);
  veil.style.background = r.theme;
  veil.className = 'veil in';
  await new Promise((f) => setTimeout(f, calm.matches ? 0 : 430));
  if (push) history.pushState(null, '', url(slug, hash));
  canvas.classList.remove('on');
  $('#main').innerHTML = r.main;
  document.title = r.title;
  mount(slug, hash);
  $('.title')?.setAttribute('tabindex', '-1');
  if (!hash) $('.title')?.focus({ preventScroll: true });
  veil.className = 'veil out';
}

const menu = $('#menu');
function closeMenu() {
  if (menu.hidden) return;
  menu.hidden = true;
  $('.menu-open').setAttribute('aria-expanded', 'false');
  document.documentElement.classList.remove('locked');
}
$('.menu-open').addEventListener('click', () => {
  menu.hidden = false;
  $('.menu-open').setAttribute('aria-expanded', 'true');
  document.documentElement.classList.add('locked');
  $('.menu-close').focus();
});
$('.menu-close').addEventListener('click', () => { closeMenu(); $('.menu-open').focus(); });
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { closeMenu(); $('.menu-open').focus(); } });

document.addEventListener('click', (e) => {
  if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
  const to = e.target.closest('[data-to]');
  if (to) { e.preventDefault(); return void go(to.dataset.to, to.dataset.hash); }
  const inPage = e.target.closest('a[href^="#"]');
  if (inPage) { e.preventDefault(); return void go(page, inPage.getAttribute('href').slice(1)); }
  const add = e.target.closest('[data-add]');
  if (add) { const id = add.dataset.add; pack.has(id) ? pack.delete(id) : pack.add(id); return savePack(); }
  const z = e.target.closest('[data-zip]');
  if (z) {
    if (z.dataset.zip === 'all') return void getZip('PrepMeCalc-Complete.zip', CATALOG, z);
    const r = bySlug[z.dataset.zip];
    return void getZip(`PrepMeCalc-${r.name.replace(/ & /g, '-').replace(/ /g, '-')}.zip`, CATALOG.filter((p) => p.category === r.category || p.file === r.launcher), z);
  }
  const get = e.target.closest('.get');
  if (get && BASE === null) {
    e.preventDefault();
    const id = get.closest('.prog').id;
    allBytes().then((d) => save(`${id}.8xp`, new Blob([decode(d[id])], { type: 'application/octet-stream' }))).catch(() => window.open(get.href, '_blank', 'noopener'));
    return;
  }
  if (e.target.closest('.tray-clear')) { pack.clear(); return savePack(); }
  const all = e.target.closest('.tray-get');
  if (all) getZip('PrepMeCalc-Pack.zip', CATALOG.filter((p) => pack.has(p.file)), all);
});
document.addEventListener('input', (e) => {
  if (e.target.id !== 'q') return;
  const words = e.target.value.toLowerCase().trim().split(/\s+/);
  let any = false;
  $$('.group').forEach((g) => {
    let n = 0;
    $$('li', g).forEach((li) => { li.hidden = !words.every((w) => li.dataset.find.includes(w)); n += !li.hidden; });
    g.hidden = !n;
    any ||= n > 0;
  });
  $('.none').hidden = any;
});
addEventListener('scroll', () => { player?.scroll(); tint(); }, { passive: true });
addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { target.px = (e.clientX / innerWidth) * 2 - 1; target.py = (e.clientY / innerHeight) * 2 - 1; } }, { passive: true });
new ResizeObserver(() => { measure(); draw(0); }).observe(document.documentElement);
if (BASE !== null) history.scrollRestoration = 'manual';
addEventListener('popstate', () => { const h = here(); if (h.slug !== page) go(h.slug, h.hash, false); else if (h.hash) jump(h.hash); });
if (BASE === null) addEventListener('hashchange', () => { const h = here(); if (h.slug !== page) go(h.slug, h.hash, false); });

const start = here(), first = start.slug in bySlug ? start.slug : '';
if (BASE === null && first !== '') $('#main').innerHTML = render(first, CATALOG, BASE).main;
// Links written for the one-page version become real addresses here.
mount(first, start.hash);
requestAnimationFrame(frame);
window.pmc = { draw, view, get scene() { return scene; }, get stage() { return stage; } };
