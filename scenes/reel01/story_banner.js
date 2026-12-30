// Renders scenes/reel01/story_banner.html to a transparent 1080x1920 PNG.
// Usage: node scenes/reel01/story_banner.js <out.png>
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT + path.sep) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html' : 'font/woff2' }); fs.createReadStream(p).pipe(r); });
(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto(`http://127.0.0.1:${srv.address().port}/scenes/reel01/story_banner.html`);
  await page.evaluate(() => document.fonts.load('800 64px Poppins'));
  await page.screenshot({ path: process.argv[2], omitBackground: true });
  await b.close(); srv.close();
})();
