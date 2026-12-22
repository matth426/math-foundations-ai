// Renders LaTeX to transparent PNG pictures for the slide builder (see beamer_theme.py).
// stdin:  {"katex": "/path/to/node_modules/katex", "items": [{"tex", "size", "color"}]}
// stdout: [{"png": base64, "w": points, "h": points}]
const fs = require('fs');
const os = require('os');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const { katex: dir, items } = JSON.parse(fs.readFileSync(0, 'utf8'));
  const katex = require(dir);
  const css = path.join(dir, 'dist', 'katex.min.css');
  const body = items.map((it) =>
    `<div><span class="eq" style="font-size:${it.size}pt;color:#${it.color}">` +
    katex.renderToString('\\displaystyle ' + it.tex, { throwOnError: true, output: 'html' }) + '</span></div>').join('\n');
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'eq-')), 'eq.html');
  fs.writeFileSync(file, `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://${css}">
<style>body{margin:0;background:transparent}.eq{display:inline-block;padding:4px;white-space:nowrap}.katex{font-size:1em}</style>${body}`);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2400, height: 1000 }, deviceScaleFactor: 3 });
  await page.goto('file://' + file);
  await page.evaluate(() => document.fonts.ready);
  const out = [];
  for (const el of await page.$$('.eq')) {
    const box = await el.boundingBox();
    const png = await el.screenshot({ omitBackground: true });
    out.push({ png: png.toString('base64'), w: box.width * 0.75, h: box.height * 0.75 });
  }
  await browser.close();
  process.stdout.write(JSON.stringify(out));
})().catch((err) => { console.error(err.message); process.exit(1); });
