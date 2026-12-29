// Render full-resolution 1080x1920 storyboard stills for Reel 02 into renders/checks/.
// Usage: node scenes/reel02/render_checks.js            -> the 4 storyboard shots from config/reel02_shots.json
//        node scenes/reel02/render_checks.js S05 11.3   -> one shot at a given timeline time
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.woff2': 'font/woff2', '.glb': 'model/gltf-binary', '.hdr': 'application/octet-stream' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT + path.sep) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r);
});
(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, 'config/reel02_shots.json')));
  const args = process.argv.slice(2);
  const PLATES = args[0] === 'plates';  // clean layout references: no captions, panels or vignette
  const jobs = PLATES ? cfg.shots.filter(s => s.id !== 'END').map(s => ({ id: s.id, t: s.check_t ?? (s.t0 + s.t1) / 2 })) : args.length ? [{ id: args[0], t: +args[1] }] :
    cfg.meta.storyboard_checks.map(id => { const s = cfg.shots.find(x => x.id === id); return { id, t: s.check_t ?? (s.t0 + s.t1) / 2 }; });
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', e.message)); page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.log('console:', m.text().slice(0, 200)); });
  await page.goto(`http://127.0.0.1:${srv.address().port}/scenes/reel02/scene.html`);
  await page.waitForFunction(() => window.__ready, null, { timeout: 60000 });
  console.log('init', JSON.stringify(await page.evaluate(() => window.init())));
  if (process.env.EVAL) console.log('eval', JSON.stringify(await page.evaluate(process.env.EVAL)));
  fs.mkdirSync(path.join(ROOT, 'renders/checks'), { recursive: true });
  for (const j of jobs) {
    const t0 = Date.now();
    const info = await page.evaluate(([t, c]) => window.renderAt(t, { clean: c }), [j.t, PLATES]);
    const png = Buffer.from((await page.evaluate(() => document.getElementById('out').toDataURL('image/png'))).split(',')[1], 'base64');
    const dir = path.join(ROOT, PLATES ? 'renders/checks/plates' : 'renders/checks'); fs.mkdirSync(dir, { recursive: true });
    const out = path.join(dir, PLATES ? `${j.id}.png` : `${j.id}_t${j.t.toFixed(1)}.png`); fs.writeFileSync(out, png);
    console.log(`${j.id} @ ${j.t}s (${info.mood}) -> ${path.relative(ROOT, out)}  ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  }
  await browser.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
