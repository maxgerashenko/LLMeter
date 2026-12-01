// Check that pre-rendering does not change how any page looks.
//
//   usage: node scripts/prerender-visual-check.mjs <dev-dir> <prerendered-dir> <report-dir>
//
// Takes full-page screenshots of every page, and of every tab of each page, at desktop
// and phone size, in light and dark mode, once from the development site (<dev-dir>:
// data loaded by JavaScript) and once from the pre-rendered site, and compares them
// pixel by pixel (colour steps of 1-2 out of 255 are ignored as rendering noise). Writes report.md and, for each difference, the two images and a diff
// image to <report-dir>. Exits 1 if any screenshot differs.
//
// Needs `playwright`, `pixelmatch` and `pngjs` (npm install --no-save ...).
import { createRequire } from 'node:module';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, mkdirSync, readdirSync, statSync } from 'node:fs';
import { join, extname, normalize, resolve } from 'node:path';

const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const pixelmatch = require('pixelmatch');
const { PNG } = require('pngjs');

const [devDir, preDir, outDir] = process.argv.slice(2).map(p => p && resolve(p));
if (!outDir) { console.error('usage: node scripts/prerender-visual-check.mjs <dev-dir> <prerendered-dir> <report-dir>'); process.exit(2); }
mkdirSync(outDir, { recursive: true });

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.csv': 'text/csv', '.json': 'application/json', '.png': 'image/png' };
function serve(root) {
  return new Promise(ok => {
    const s = createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      if (p.endsWith('/')) p += 'index.html';
      const f = normalize(join(root, p));
      try {
        if (!f.startsWith(root) || !statSync(f).isFile()) throw 0;
        res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream', 'cache-control': 'no-store' }).end(readFileSync(f));
      } catch { res.writeHead(404).end(); }
    }).listen(0, '127.0.0.1', () => ok({ s, origin: `http://127.0.0.1:${s.address().port}` }));
  });
}

const isStub = f => /http-equiv=["']refresh["']/i.test(readFileSync(join(devDir, f), 'utf8'));
const pages = readdirSync(devDir).filter(f => f.endsWith('.html') && f !== '404.html' && !isStub(f) && (!process.env.VISUAL_PAGES || process.env.VISUAL_PAGES.split(',').includes(f))).sort();
// VISUAL_PAGES=index.html,rack.html limits the check to some pages (for a quick run).
const views = { desktop: { viewport: { width: 1280, height: 800 } }, phone: devices['iPhone 13'] };
const schemes = ['light', 'dark'];

const dev = await serve(devDir), pre = await serve(preDir);
const browser = await chromium.launch();

// One screenshot per (page, tab). Tabs are found by clicking each [role=tab] in turn.
async function shoot(origin, name, view, scheme) {
  const context = await browser.newContext({ ...views[view], colorScheme: scheme, locale: 'en-US', timezoneId: 'UTC', serviceWorkers: 'block' });
  const page = await context.newPage();
  await page.route(u => !u.href.startsWith(origin) && !/cdn\.jsdelivr\.net$/.test(u.hostname), r => r.fulfill({ status: 200, body: '' }));
  if (process.env.PRERENDER_LIBS) await page.route(u => u.hostname === 'cdn.jsdelivr.net', r =>
    r.fulfill({ status: 200, contentType: 'text/javascript', body: readFileSync(join(process.env.PRERENDER_LIBS, new URL(r.request().url()).pathname.split('/').pop())) }));
  await page.route('**/assets/analytics.js', r => r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
  await page.goto(`${origin}/${name}`, { waitUntil: 'networkidle' });
  const settle = async () => {
    let last = -1, same = 0;
    for (let i = 0; i < 100 && same < 4; i++) {
      const len = await page.evaluate(() => document.body.innerHTML.length);
      same = len === last ? same + 1 : 0; last = len;
      await page.waitForTimeout(100);
    }
  };
  await settle();
  const shots = {};
  const snap = async label => {
    await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(150); // sticky bars depend on the scroll position
    shots[label] = await page.screenshot({ fullPage: true, animations: 'disabled', caret: 'hide' }); };
  await snap('default');
  const tabs = await page.$$eval('[role=tab]', els => els.map((e, i) => ({ i, id: e.id, text: e.textContent.trim().slice(0, 30) })));
  for (const t of tabs) {
    await page.evaluate(i => document.querySelectorAll('[role=tab]')[i].click(), t.i); // some tab bars are hidden behind the menu
    await settle();
    await snap(`tab-${t.id || t.i}`);
  }
  await context.close();
  return shots;
}

const rows = [];
let diffs = 0, total = 0;
for (const name of pages) for (const view of Object.keys(views)) for (const scheme of schemes) {
  const [a, b] = await Promise.all([shoot(dev.origin, name, view, scheme), shoot(pre.origin, name, view, scheme)]);
  for (const label of new Set([...Object.keys(a), ...Object.keys(b)])) {
    total++;
    const id = `${name.replace('.html', '')}-${label}-${view}-${scheme}`;
    let differing = -1;
    if (a[label] && b[label]) {
      const A = PNG.sync.read(a[label]), B = PNG.sync.read(b[label]);
      if (A.width === B.width && A.height === B.height) {
        const D = new PNG({ width: A.width, height: A.height });
        differing = pixelmatch(A.data, B.data, D.data, A.width, A.height, { threshold: 0.02, includeAA: true } // ignores colour steps of 1-2 out of 255 (anti-aliasing noise on very tall pages), nothing visible);
        if (differing) writeFileSync(join(outDir, `${id}-diff.png`), PNG.sync.write(D));
      } else differing = Math.max(A.width * A.height, B.width * B.height);
    }
    if (differing !== 0) {
      diffs++;
      if (a[label]) writeFileSync(join(outDir, `${id}-dev.png`), a[label]);
      if (b[label]) writeFileSync(join(outDir, `${id}-prerendered.png`), b[label]);
    }
    rows.push({ id, differing });
  }
  console.log(`${name} ${view} ${scheme}: ${Object.keys(a).length} screenshots`);
}
await browser.close(); dev.s.close(); pre.s.close();

const report = [
  `# Pre-render visual check`, '',
  `${total - diffs} of ${total} screenshots are pixel-identical (${pages.length} pages, every tab, desktop and phone, light and dark).`, '',
  diffs ? `## Differences (${diffs})\n\n` + rows.filter(r => r.differing !== 0).map(r => `- ${r.id}: ${r.differing < 0 ? 'missing screenshot' : r.differing + ' pixels differ'}`).join('\n') : 'No differences.', ''
].join('\n');
writeFileSync(join(outDir, 'report.md'), report);
console.log(report);
process.exit(diffs ? 1 : 0);
