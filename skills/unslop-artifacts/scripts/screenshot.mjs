#!/usr/bin/env node
// Photographs a local artifact the way its readers will see it: desktop and phone, light and dark theme.
//
//   node screenshot.mjs page.html [out-dir] [--reduced] [--chrome=/path/to/chrome]
//
// Wraps the file in the skeleton that claude.ai adds when publishing (doctype, viewport, reset) and in the
// artifact CSP, so anything that would be blocked online fails here too. For each view (desktop-light,
// desktop-dark, phone-light, phone-dark) it saves the first screen and the whole page in slices 2.5 screens
// tall (up to 16000 px), and reports: JavaScript errors and CSP violations, resources that failed to load,
// horizontal scroll, text still invisible after load (opacity 0 or hidden), fonts declared but not loaded.
// It also writes text.txt, the visible text after scripts ran, for check.py --text.
// --reduced adds phone-reduced with prefers-reduced-motion: reduce.
// No dependencies: Node 22+ and a Chrome or Chromium (--chrome=<path>, a Playwright download, or a system install).
import { spawn } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync, mkdirSync, mkdtempSync, readdirSync, rmSync } from 'node:fs';
import { tmpdir, homedir } from 'node:os';
import { join, resolve, basename } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const reduced = args.includes('--reduced');
const chromeArg = (args.find((a) => a.startsWith('--chrome=')) || '').slice('--chrome='.length);
const [file, outArg] = args.filter((a) => !a.startsWith('--'));
if (!file) { console.error('usage: node screenshot.mjs page.html [out-dir] [--reduced] [--chrome=/path/to/chrome]'); process.exit(2); }
if (typeof WebSocket === 'undefined') { console.error('Node 22+ is required (built-in WebSocket missing).'); process.exit(2); }
const out = resolve(outArg || join(tmpdir(), 'screenshot-' + basename(file, '.html')));
mkdirSync(out, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function findChrome() {
  if (chromeArg) { if (existsSync(chromeArg)) return chromeArg; console.error(`--chrome: ${chromeArg} not found, looking elsewhere`); }
  const localAppData = join(homedir(), 'AppData/Local');
  // Playwright downloads: Linux, macOS, Windows
  const caches = [join(homedir(), '.cache/ms-playwright'), join(homedir(), 'Library/Caches/ms-playwright'),
    join(localAppData, 'ms-playwright'), '/opt/pw-browsers'];
  const inside = ['chrome-headless-shell-linux64/chrome-headless-shell', 'chrome-linux64/chrome', 'chrome-linux/chrome',
    'chrome-headless-shell-mac-arm64/chrome-headless-shell', 'chrome-headless-shell-mac-x64/chrome-headless-shell',
    'chrome-mac/Chromium.app/Contents/MacOS/Chromium', 'chrome-mac-arm64/Chromium.app/Contents/MacOS/Chromium',
    'chrome-headless-shell-win64/chrome-headless-shell.exe', 'chrome-win/chrome.exe', 'chrome-win64/chrome.exe'];
  for (const base of caches) {
    if (!base || !existsSync(base)) continue;
    for (const d of readdirSync(base).sort().reverse()) for (const rel of inside) {
      const p = join(base, d, rel);
      if (existsSync(p)) return p;
    }
  }
  const pf = 'C:\\Program Files', pf86 = 'C:\\Program Files (x86)';
  for (const p of ['/opt/pw-browsers/chromium', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable', '/snap/bin/chromium',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
    join(pf, 'Google/Chrome/Application/chrome.exe'), join(pf86, 'Google/Chrome/Application/chrome.exe'),
    join(localAppData, 'Google/Chrome/Application/chrome.exe'),
    join(pf86, 'Microsoft/Edge/Application/msedge.exe')]) if (existsSync(p)) return p;
  return null;
}

// The publishing skeleton: the file holds only the content.
let html = readFileSync(file, 'utf8');
// The same CSP as a published artifact: what would be blocked online errors here.
const csp = "default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval' blob: https://cdnjs.cloudflare.com https://cdn.jsdelivr.net/npm/ https://unpkg.com https://cdn.tailwindcss.com https://code.jquery.com; " +
  "style-src 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com data:; img-src data: blob: file:; media-src data: blob: file:; connect-src file: data: blob:; worker-src blob:";
if (!/<!doctype/i.test(html.slice(0, 500))) {
  html = `<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="${csp}"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>${html}</body></html>`;
}
const tmp = mkdtempSync(join(tmpdir(), 'screenshot-'));
const page = join(tmp, 'index.html');
writeFileSync(page, html);

const exe = findChrome();
if (!exe) { console.error('No Chrome or Chromium found: pass --chrome=<path to its executable>.'); process.exit(2); }
// --no-sandbox only on Linux, where servers and containers often lack a usable sandbox; we only open files we wrote.
const flags = ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${join(tmp, 'profile')}`,
  '--hide-scrollbars', '--mute-audio', '--force-color-profile=srgb', '--enable-unsafe-swiftshader', 'about:blank'];
if (process.platform === 'linux') flags.unshift('--no-sandbox');
const proc = spawn(exe, flags, { stdio: ['ignore', 'ignore', 'pipe'] });
const cleanup = () => { try { proc.kill('SIGKILL'); } catch {} try { rmSync(tmp, { recursive: true, force: true }); } catch {} };
process.on('exit', cleanup);

const wsUrl = await new Promise((ok, ko) => {
  let buf = '';
  const t = setTimeout(() => ko(new Error('Chrome did not start within 20 s')), 20000);
  proc.stderr.on('data', (d) => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) { clearTimeout(t); ok(m[1]); } });
});
const ws = new WebSocket(wsUrl);
await new Promise((ok) => (ws.onopen = ok));
let id = 0; const pending = new Map(); const listeners = [];
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { const [ok, ko] = pending.get(m.id); pending.delete(m.id); m.error ? ko(new Error(m.error.message)) : ok(m.result); }
  else if (m.method) for (const f of listeners) f(m);
};
const send = (method, params = {}, sessionId) => new Promise((ok, ko) => {
  const i = ++id; pending.set(i, [ok, ko]); ws.send(JSON.stringify({ id: i, method, params, ...(sessionId && { sessionId }) }));
});

const views = [
  ['desktop-light', 1280, 800, 'light', false],
  ['desktop-dark', 1280, 800, 'dark', false],
  ['phone-light', 390, 844, 'light', false],
  ['phone-dark', 390, 844, 'dark', false],
];
if (reduced) views.push(['phone-reduced', 390, 844, 'light', true]);

const found = { errors: new Set(), resources: new Set() };
const slices = {};
for (const [name, w, h, theme, reduce] of views) {
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  const s = (m, p) => send(m, p, sessionId);
  listeners.length = 0;
  listeners.push((m) => {
    if (m.sessionId !== sessionId) return;
    if (m.method === 'Runtime.exceptionThrown') found.errors.add((m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text).split('\n')[0]);
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') found.errors.add(m.params.args.map((a) => a.value ?? a.description).join(' ').slice(0, 200));
    if (m.method === 'Log.entryAdded' && /security|violat|refused/i.test(m.params.entry.text)) found.errors.add('CSP: ' + m.params.entry.text.slice(0, 220));
    if (m.method === 'Network.loadingFailed' && !m.params.canceled) found.resources.add(m.params.errorText + ' ' + (m.params.requestId || ''));
    if (m.method === 'Network.responseReceived' && m.params.response.status >= 400) found.resources.add(m.params.response.status + ' ' + m.params.response.url);
  });
  await s('Page.enable'); await s('Runtime.enable'); await s('Network.enable'); await s('Log.enable');
  await s('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 500 });
  await s('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: theme }, { name: 'prefers-reduced-motion', value: reduce ? 'reduce' : 'no-preference' }] });
  const loaded = new Promise((ok) => listeners.push((m) => m.sessionId === sessionId && m.method === 'Page.loadEventFired' && ok()));
  await s('Page.navigate', { url: pathToFileURL(page).href });
  await Promise.race([loaded, sleep(20000)]);
  await sleep(2500); // entrance animations

  if (name === 'phone-light' || name === 'desktop-light') {
    const { result } = await s('Runtime.evaluate', { returnByValue: true, expression: `(() => {
      const vw = document.documentElement.clientWidth;
      const wide = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect(); if (r.right <= vw + 1) return false;
        for (let p = el.parentElement; p; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') return false; }
        return true;
      }).slice(0, 5).map(el => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : '') + ' (' + Math.round(el.getBoundingClientRect().right) + 'px)');
      // text laid out on the page but transparent or hidden (display:none on purpose, like other languages or tabs, does not count)
      const invisible = [...document.querySelectorAll('h1,h2,h3,p,li,figcaption,td')].filter(el => {
        if (!el.textContent.trim() || !el.getClientRects().length || el.closest('details:not([open])')) return false;
        for (let n = el; n && n !== document.body; n = n.parentElement) { const cs = getComputedStyle(n); if (cs.opacity === '0' || cs.visibility === 'hidden') return true; }
        return false;
      }).length;
      const failed = [...document.fonts].filter(f => f.status === 'error').map(f => f.family);
      // family and weight actually used by titles and text: a font is "not loaded" if no loaded face exists for it
      const used = new Map([...document.querySelectorAll('h1,h2,h3,p')].map(el => { const cs = getComputedStyle(el); const f = cs.fontFamily.split(',')[0].replace(/["']/g,'').trim(); return [f + '|' + cs.fontWeight, [f, cs.fontWeight]]; }));
      const notLoaded = [...new Set([...used.values()].filter(([f]) => !/^(system-ui|sans-serif|serif|monospace|-apple-system|ui-\\w+)$/.test(f) && ![...document.fonts].some(x => x.family.replace(/["']/g,'') === f && x.status === 'loaded')).map(([f]) => f))];
      return { scrollW: document.documentElement.scrollWidth, vw, wide, invisible, failed, notLoaded, height: document.documentElement.scrollHeight, text: document.body.innerText };
    })()` });
    const r = result.value;
    if (name === 'desktop-light') writeFileSync(join(out, 'text.txt'), r.text);
    console.log(`\n${name}: width ${r.vw}px, page height ${r.height}px`);
    if (r.scrollW > r.vw + 1) console.log(`  [BLOCK] horizontal scroll: ${r.scrollW}px on ${r.vw}px. Elements: ${r.wide.join(', ') || '?'}`);
    if (r.invisible) console.log(`  [BLOCK] ${r.invisible} text blocks still invisible after 2.5 s (opacity 0 or hidden): the page must be complete at rest`);
    if (r.failed.length || r.notLoaded.length) console.log(`  [REVIEW] fonts not loaded: ${[...new Set([...r.failed, ...r.notLoaded])].join(', ')}`);
  }

  // first screen (what the preview and a shared link show), then the whole page in readable slices
  const first = await s('Page.captureScreenshot', { format: 'png' });
  writeFileSync(join(out, name + '-0-first-screen.png'), Buffer.from(first.data, 'base64'));
  const { contentSize } = await s('Page.getLayoutMetrics');
  const total = Math.min(Math.ceil(contentSize.height), 16000);
  const slice = Math.round(h * 2.5);
  for (let y = 0, n = 1; y < total; y += slice, n++) {
    const { data } = await s('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y, width: w, height: Math.min(slice, total - y), scale: 1 } });
    writeFileSync(join(out, `${name}-${n}.png`), Buffer.from(data, 'base64'));
    slices[name] = n;
  }
  await send('Target.closeTarget', { targetId });
}

if (found.errors.size) console.log(`\n[BLOCK] JavaScript errors:\n  ${[...found.errors].slice(0, 8).join('\n  ')}`);
if (found.resources.size) console.log(`\n[BLOCK] resources that failed to load:\n  ${[...found.resources].slice(0, 8).join('\n  ')}`);
console.log(`\nScreenshots in ${out}: for each view <view>-0-first-screen.png and the whole page in slices <view>-1..N.png`);
console.log('  ' + Object.entries(slices).map(([k, n]) => `${k}: ${n} slices`).join(', '));
console.log(`Visible text after scripts in ${join(out, 'text.txt')}: pass it to check.py with --text`);
ws.close(); cleanup(); process.exit(0);
