// Renders a page's window.go() data-URL to an image. Usage: node scenes/lady/shot.js <page under /scenes/lady> <out.jpg>
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT + path.sep) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } fs.createReadStream(p).pipe(r); });
(async () => { await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => console.error('page error:', e.message));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/scenes/lady/${process.argv[2]}`); const d = await pg.evaluate(() => window.go());
  fs.writeFileSync(process.argv[3], Buffer.from(d.split(',')[1], 'base64')); await b.close(); srv.close(); })().catch(e => { console.error(e); process.exit(1); });
