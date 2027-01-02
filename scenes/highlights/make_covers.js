// Renders the Highlight covers to final/highlights/*.png. Usage: node scenes/highlights/make_covers.js
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const COVERS = [['01_82to50', '🦋', '82→50 kg'], ['02_my_plate', '🍽️', 'My Plate'], ['03_30_days', '30', 'Days'], ['04_your_qs', '💬', 'Your Qs']];
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT + path.sep) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } fs.createReadStream(p).pipe(r); });
(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto(`http://127.0.0.1:${srv.address().port}/scenes/highlights/covers.html`); await pg.evaluate(() => window.ready());
  for (const [name, icon, word] of COVERS) { const d = await pg.evaluate(([i, w]) => window.draw(i, w), [icon, word]);
    fs.writeFileSync(path.join(ROOT, 'final/highlights', name + '.png'), Buffer.from(d.split(',')[1], 'base64')); console.log('wrote', name); }
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
