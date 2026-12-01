// Pre-render the website for production (SEO).
//
//   usage: node scripts/prerender.mjs <site-dir> [--verify]
//
// Opens every page of <site-dir> in headless Chromium, waits until the page has loaded
// its data (the CSV files are read by JavaScript in the browser), and writes the
// resulting HTML back over the page. The output has the tables, chart labels and text
// in the markup, so crawlers see them without running JavaScript. The scripts stay in
// the page, so charts, filters and tabs still work in the browser.
//
// Every tab of a page is in the page's HTML (inactive panels are only hidden), so one
// render per page covers all hash tabs (#all, #spark, #quality, ...).
//
// The build fails (exit code 1) if a page still shows "Loading", has a script error,
// or requests something that does not load (a data 404).
//
// --verify also loads each pre-rendered page again and checks that its script
// rebuilds exactly the same content (no duplicated rows or charts).
//
// Offline use: PRERENDER_LIBS=<dir> serves the CDN script (cytoscape) from <dir>/<file name>.
//
// Needs the `playwright` npm package and its Chromium (see README, "Build the production site").
import { createRequire } from 'node:module';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, extname, normalize, resolve } from 'node:path';

// require() also finds a global or NODE_PATH install of playwright, which import does not.
const { chromium } = createRequire(import.meta.url)('playwright');

const args = process.argv.slice(2);
const verify = args.includes('--verify') || process.env.PRERENDER_VERIFY === '1';
const root = resolve(args.find(a => !a.startsWith('--')) || '');
if (!args.some(a => !a.startsWith('--'))) { console.error('usage: node scripts/prerender.mjs <site-dir> [--verify]'); process.exit(2); }

// Pages that are not content pages: the 404 page and the redirect stub.
const SKIP = new Set(['404.html', 'anthropic.html']);
// Any page with a meta refresh is a redirect stub and is left as it is.
const pages = readdirSync(root).filter(f => f.endsWith('.html') && !SKIP.has(f)
  && !/http-equiv=["']refresh["']/i.test(readFileSync(join(root, f), 'utf8'))).sort();

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.csv': 'text/csv', '.json': 'application/json', '.png': 'image/png', '.xml': 'application/xml', '.txt': 'text/plain' };
const server = createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const file = normalize(join(root, p));
  if (!file.startsWith(root)) { res.writeHead(403).end(); return; }
  try {
    if (!statSync(file).isFile()) throw new Error('not a file');
    res.writeHead(200, { 'content-type': TYPES[extname(file)] || 'application/octet-stream', 'cache-control': 'no-store' });
    res.end(readFileSync(file));
  } catch { res.writeHead(404).end('not found'); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const origin = `http://127.0.0.1:${server.address().port}`;

const NOTE = '<!-- Pre-rendered at build time from the CSV data in /data. The tables and chart text are already in this HTML; JavaScript still enhances charts, tabs and filters. -->';

// Open one page, wait until its data is in, return {html, body} or throw with the problems.
async function render(context, name) {
  const page = await context.newPage();
  const problems = [];
  page.on('pageerror', e => problems.push(`script error: ${e.message}`));
  page.on('console', m => { if (m.type() === 'error') problems.push(`console error: ${m.text()}`); });
  page.on('requestfailed', r => problems.push(`request failed: ${r.url().replace(origin, '')} (${r.failure()?.errorText})`));
  page.on('response', r => { if (r.status() >= 400) problems.push(`HTTP ${r.status()}: ${r.url().replace(origin, '')}`); });
  // Only the site itself and the one library CDN it uses are reachable while rendering (the
  // pages of a pull request are untrusted). Web fonts are not needed to render content, so
  // they are answered with an empty file. Anything else fails the build.
  await page.route(u => !u.href.startsWith(origin), route => {
    const host = new URL(route.request().url()).hostname;
    if (/^fonts\.(googleapis|gstatic)\.com$/.test(host)) return route.fulfill({ status: 200, contentType: 'text/css', body: '' });
    if (host === 'cdn.jsdelivr.net' && !process.env.PRERENDER_LIBS) return route.continue();
    if (host === 'cdn.jsdelivr.net') {
      const file = join(process.env.PRERENDER_LIBS, new URL(route.request().url()).pathname.split('/').pop());
      return route.fulfill({ status: 200, contentType: 'text/javascript', body: readFileSync(file) });
    }
    return route.abort();
  });
  // No analytics hits from the build, and no analytics script tag added to the saved HTML.
  await page.route('**/assets/analytics.js', route => route.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
  await page.goto(`${origin}/${name}`, { waitUntil: 'networkidle' });
  // Wait until no placeholder text is left and the content stops changing.
  const deadline = Date.now() + 20000;
  let last = '', stable = 0;
  while (Date.now() < deadline) {
    const state = await page.evaluate(() => ({ loading: /Loading( data| runs)?…|Loading\.\.\./.test(document.body.innerText + document.body.textContent), len: document.body.innerHTML.length }));
    const key = `${state.loading}:${state.len}`;
    stable = key === last ? stable + 1 : 0;
    last = key;
    if (!state.loading && stable >= 3) break;
    await page.waitForTimeout(100);
  }
  const loading = await page.evaluate(() => /Loading( data| runs)?…|Loading\.\.\./.test(document.body.textContent));
  if (loading) problems.push('page still shows "Loading" after 20 s');
  const html = await page.evaluate(() => {
    document.documentElement.removeAttribute('data-prerendered');
    document.documentElement.removeAttribute('data-theme'); // the viewer's saved choice, not content
    // The source graph is drawn on a canvas by cytoscape: leave it for the browser to draw.
    const cy = document.getElementById('cy');
    if (cy) { cy.textContent = ''; cy.removeAttribute('style'); }
    return document.documentElement.outerHTML;
  });
  const body = html;
  await page.close();
  if (problems.length) throw new Error(`${name}:\n  - ${[...new Set(problems)].join('\n  - ')}`);
  return { html, body };
}

const browser = await chromium.launch();
const failures = [];
const rendered = {};
const queue = [...pages];
async function worker() {
  // A new context per page: no saved theme or tier choice leaks into the output.
  while (queue.length) {
    const name = queue.shift();
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: 'light', locale: 'en-US', timezoneId: 'UTC', serviceWorkers: 'block' });
    try { rendered[name] = await render(context, name); }
    catch (e) { failures.push(e.message); }
    await context.close();
  }
}
await Promise.all(Array.from({ length: Math.min(4, pages.length) }, worker));

if (!failures.length) {
  for (const name of pages) {
    const doctype = '<!DOCTYPE html>';
    const html = rendered[name].html.replace('<html', '<html data-prerendered');
    writeFileSync(join(root, name), `${doctype}\n${NOTE}\n${html}`);
  }
  if (verify) {
    // The scripts run again on the pre-rendered page and must produce the same content.
    for (const name of pages) {
      const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: 'light', locale: 'en-US', timezoneId: 'UTC', serviceWorkers: 'block' });
      try {
        const again = await render(context, name);
        if (again.body !== rendered[name].body) {
          const a = rendered[name].body.replace(/></g, '>\n<').split('\n'), b = again.body.replace(/></g, '>\n<').split('\n');
          let i = 0; while (i < a.length && a[i] === b[i]) i++;
          failures.push(`${name}: the page changes when its scripts run on the pre-rendered HTML (duplicated or missing content). First difference, line ${i}:\n    rendered: ${(a[i] || '').slice(0, 160)}\n    again:    ${(b[i] || '').slice(0, 160)}`);
        }
      } catch (e) { failures.push(e.message); }
      await context.close();
    }
  }
}
await browser.close();
server.close();

if (failures.length) {
  for (const f of failures) console.error(`::error::pre-render failed: ${f}`);
  process.exit(1);
}
console.log(`Pre-rendered ${pages.length} pages: ${pages.join(', ')}`);
