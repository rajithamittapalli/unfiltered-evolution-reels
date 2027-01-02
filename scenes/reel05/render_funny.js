// Render Reel 02 frames from scenes/reel05/lady_compositor.html into an MP4 (1080x1920, 30 fps).
// Usage: node scenes/reel05/render.js <out.mp4> [--from N] [--to N] [--still N out.png]
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const args = process.argv.slice(2), opt = k => { const i = args.indexOf(k); return i < 0 ? null : args[i + 1]; };

const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT + path.sep) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r);
});

(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto(`http://127.0.0.1:${srv.address().port}/scenes/reel05/lady_compositor.html?cfg=/config/reel05_funny.json`);
  const info = await page.evaluate(() => window.init()); info.last_frame = info.frames; info.shots = info.shots;
  const grab = async f => Buffer.from((await page.evaluate(f => { window.renderFrame(f); return document.getElementById('out').toDataURL('image/jpeg', 0.93); }, f)).split(',')[1], 'base64');

  if (opt('--still')) {                                  // single frame check
    fs.writeFileSync(args[args.indexOf('--still') + 2], await grab(+opt('--still')));
  } else {
    const out = args[0], from = +(opt('--from') ?? 0), to = +(opt('--to') ?? info.last_frame);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let f = from; f < to; f++) {
      const buf = await grab(f);
      if (!ff.stdin.write(buf)) await new Promise(ok => ff.stdin.once('drain', ok));
      if ((f - from) % 60 === 0) console.log(`frame ${f}/${to}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end(); await new Promise(ok => ff.on('close', ok));
    console.log(JSON.stringify({ out, frames: to - from, shots: info.shots, seconds: ((Date.now() - t0) / 1000).toFixed(1) }));
  }
  await browser.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
