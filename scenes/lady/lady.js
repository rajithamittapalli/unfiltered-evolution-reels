// "Lady": a code-drawn 2D anime-style character (no AI images). Head centre is (0,0), head ≈ 330 units wide.
// drawLady(g, {x, y, s, t, expr, pose, full, outfit, tears, blush})
//   expr: 'determined' | 'sleepy' | 'happy' | 'cry' | 'shy' | 'smile' | 'joy' | 'sad'
//   pose: 'down' | 'phone' | 'wipe' | 'shy' | 'cheer' | 'fists'
//   full: 0 (slim) .. 1 (fuller face and body)   outfit: {main, dark, trim}   char: 'lady' (default) | 'meghu'
(function () {
let SKIN = '#E0A982', SKIN_SH = '#C98B66', LINE = '#3B2420', HAIR = '#22161B', HAIR_HI = '#4A3140', HAIR_SH = '#150D11';
let IRIS_A = '#8A4B22', IRIS_B = '#3A1A0B', BLUSH = 'rgba(232,110,120,';
// o.char picks the character: 'lady' (long braid, jasmine, bindi, mint kurti) 'meghu' (open wavy hair, jhumkas, coral salwar kurti with a mustard dupatta) or 'stripes' (the same wavy hair, silver hoops, a navy-and-white striped cardigan)
const CHARS = {
  lady: { SKIN: '#E0A982', SKIN_SH: '#C98B66', HAIR: '#22161B', HAIR_HI: '#4A3140', HAIR_SH: '#150D11', IRIS_A: '#8A4B22', IRIS_B: '#3A1A0B', BLUSH: 'rgba(232,110,120,', outfit: { main: '#7CC8B0', dark: '#4E9C86', trim: '#D9A55B' } },
  stripes: { SKIN: '#E2B08A', SKIN_SH: '#C48F6A', HAIR: '#2E1D17', HAIR_HI: '#5A3A2C', HAIR_SH: '#1C110C', IRIS_A: '#7A4A22', IRIS_B: '#2E1608', BLUSH: 'rgba(226,110,120,', outfit: { main: '#F4F0E6', dark: '#DCD4C4', trim: '#1F2A4A', stripes: '#1F2A4A', long: true, hoops: true } },
  meghu: { SKIN: '#C68A63', SKIN_SH: '#A8704E', HAIR: '#3A2218', HAIR_HI: '#6E4432', HAIR_SH: '#24140E', IRIS_A: '#6B4A22', IRIS_B: '#2A1608', BLUSH: 'rgba(214,92,110,', outfit: { main: '#EE8A7C', dark: '#C9655A', trim: '#E2B24C', dupatta: '#F4C552', dupatta_dark: '#D9A233' } },
};
const lerp = (a, b, k) => a + (b - a) * k;
const WAVY = o => o.char === 'meghu' || o.char === 'stripes';

function path(g, pts, close = true) { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) { const p = pts[i]; p.length === 6 ? g.bezierCurveTo(...p) : p.length === 4 ? g.quadraticCurveTo(...p) : g.lineTo(p[0], p[1]); }
  if (close) g.closePath(); }
function fillStroke(g, fill, lw = 5, stroke = LINE) { g.fillStyle = fill; g.fill(); if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.lineJoin = 'round'; g.stroke(); } }

function hairBack(g, o) {                       // mass behind the head and the long braid over her left shoulder
  const sw = Math.sin(o.t * 1.3) * 6;
  if (WAVY(o)) {                         // long open wavy hair falling behind the shoulders
    const pts = [], N = 26; for (let i = 0; i <= N; i++) { const k = i / N, y = lerp(-60, 640, k), wv = Math.sin(k * 11 + o.t * 1.6) * 30 * Math.min(1, k * 3);
      pts.push([-(190 + 70 * Math.min(1, k * 2.2)) + wv + sw * k, y]); }
    g.beginPath(); g.moveTo(-168, -30); g.bezierCurveTo(-190, -200, -60, -252, 0, -247); g.bezierCurveTo(60, -252, 190, -200, 168, -30);
    for (let i = 0; i <= N; i++) { const [x, y] = pts[i]; g.lineTo(-x + Math.sin(i * 0.9) * 4, y); }
    for (let i = 0; i <= 8; i++) { const x = lerp(250, -250, i / 8), y = 640 + (i % 2 ? 40 : 0); g.lineTo(x + sw, y); }
    for (let i = N; i >= 0; i--) { const [x, y] = pts[i]; g.lineTo(x, y); }
    g.closePath(); fillStroke(g, HAIR, 5);
    g.strokeStyle = HAIR_HI; g.lineWidth = 6; g.lineCap = 'round'; for (const sx of [-1, 1]) { g.beginPath(); for (let i = 0; i <= 20; i++) { const k = i / 20; g.lineTo(sx * (215 + 30 * k) + Math.sin(k * 11 + o.t * 1.6) * 26, lerp(60, 560, k)); } g.stroke(); }
    return; }
  path(g, [[-178, -30], [-200, -200, -60, -250, 0, -245], [60, -250, 200, -200, 178, -30], [190, 80, 175, 170, 150, 230], [-150, 230], [-175, 170, -190, 80, -178, -30]]);
  fillStroke(g, HAIR, 5);
}
function braid(g, o) {
  if (WAVY(o)) return;
  const sw = Math.sin(o.t * 1.3) * 6;
  // braid: overlapping lobes from behind the left ear down over the chest
  for (let i = 0; i < 15; i++) { const k = i / 14, bx = lerp(-150, -172, k) + Math.sin(k * 3 + o.t * 1.3) * 8 + sw * k, by = lerp(170, 700, k), r = lerp(40, 28, k);
    g.save(); g.translate(bx, by); g.rotate(i % 2 ? 0.55 : -0.55); g.beginPath(); g.ellipse(0, 0, r, r * 0.62, 0, 0, 7); fillStroke(g, i % 2 ? HAIR : '#2E1E26', 4);
    g.strokeStyle = HAIR_HI; g.lineWidth = 4; g.beginPath(); g.ellipse(0, -r * 0.15, r * 0.6, r * 0.25, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); g.restore(); }
  const ty = 740; g.fillStyle = o.outfit.trim; g.beginPath(); g.ellipse(-178 + sw, ty - 10, 26, 14, 0, 0, 7); g.fill(); g.lineWidth = 4; g.strokeStyle = LINE; g.stroke();
  path(g, [[-198 + sw, ty], [-190 + sw, ty + 70], [-178 + sw, ty + 60], [-166 + sw, ty + 72], [-158 + sw, ty]]); fillStroke(g, HAIR, 4);
}

function body(g, o) {
  const f = o.full, sh = 215 + 70 * f, waist = 180 + 95 * f, c = o.outfit;
  // neck
  path(g, [[-42, 140], [-46, 250], [46, 250], [42, 140]]); fillStroke(g, SKIN, 5);
  g.fillStyle = SKIN_SH; path(g, [[-42, 150], [0, 205, 42, 150], [42, 175], [0, 225, -42, 175]]); g.fill();
  // torso (kurti)
  path(g, [[-70, 235], [-sh + 30, 255, -sh, 300], [-sh - 20, 420, -waist - 10, 700, -waist, 1100], [waist, 1100], [waist + 10, 700, sh + 20, 420, sh, 300], [sh - 30, 255, 70, 235]]);
  fillStroke(g, c.main, 6);
  // neckline with gold trim
  path(g, [[-70, 236], [0, 330, 70, 236]], false); g.lineWidth = 16; g.strokeStyle = c.trim; g.stroke(); g.lineWidth = 4; g.strokeStyle = LINE; g.stroke();
  // fold shading
  g.fillStyle = c.dark; path(g, [[sh - 20, 330], [sh, 600, waist + 5, 900, waist - 40, 1100], [waist - 80, 1100], [waist - 30, 800, sh - 40, 560, sh - 60, 330]]); g.globalAlpha = 0.55; g.fill(); g.globalAlpha = 1;
  path(g, [[-waist * 0.15, 600], [-waist * 0.1, 800, -waist * 0.2, 1100]], false); g.lineWidth = 4; g.strokeStyle = c.dark; g.stroke();
  if (c.stripes) { g.save(); path(g, [[-70, 235], [-sh + 30, 255, -sh, 300], [-sh - 20, 420, -waist - 10, 700, -waist, 1100], [waist, 1100], [waist + 10, 700, sh + 20, 420, sh, 300], [sh - 30, 255, 70, 235]]); g.clip();
    g.fillStyle = c.stripes; for (let y = 350; y < 1100; y += 86) g.fillRect(-400, y, 800, 26); g.fillRect(-16, 300, 32, 800); g.fillStyle = '#9AA3B5'; for (let y = 380; y < 1100; y += 150) { g.beginPath(); g.arc(0, y, 10, 0, 7); g.fill(); } g.restore();
    path(g, [[-70, 236], [0, 310, 70, 236]], false); g.lineWidth = 18; g.strokeStyle = c.stripes; g.stroke(); }
  if (c.dupatta) { path(g, [[-sh + 10, 280], [-sh + 120, 250], [0, 560, waist - 40, 900, waist + 10, 1040], [waist - 60, 1100], [waist - 140, 900, -120, 620, -sh - 10, 400]]); fillStroke(g, c.dupatta, 5);
    g.strokeStyle = c.dupatta_dark; g.lineWidth = 10; path(g, [[-sh + 20, 330], [-100, 640, waist - 130, 930, waist - 40, 1090]], false); g.stroke();
    g.strokeStyle = c.trim; g.lineWidth = 6; g.setLineDash([4, 14]); g.lineCap = 'round'; path(g, [[-sh + 120, 262], [10, 560, waist - 30, 890, waist + 2, 1030]], false); g.stroke(); g.setLineDash([]); }
}

function arm(g, o, side, shoulder, elbow, hand, fist = true) {    // sleeve to the elbow, skin forearm, round hand
  const c = o.outfit; g.lineCap = 'round';
  g.lineWidth = 88; g.strokeStyle = LINE; g.beginPath(); g.moveTo(...shoulder); g.lineTo(...elbow); g.stroke();
  g.lineWidth = 78; g.strokeStyle = c.main; g.stroke();
  g.lineWidth = 62; g.strokeStyle = LINE; g.beginPath(); g.moveTo(...elbow); g.lineTo(...hand); g.stroke();
  g.lineWidth = 52; g.strokeStyle = c.long ? c.main : SKIN; g.stroke();
  if (c.stripes) { g.lineCap = 'butt'; g.strokeStyle = c.stripes; for (const [a, b, w, f] of [[shoulder, elbow, 76, 0.45], [shoulder, elbow, 76, 0.8], [elbow, hand, 50, 0.35], [elbow, hand, 50, 0.85]]) { const x = lerp(a[0], b[0], f), y = lerp(a[1], b[1], f), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy);
      g.lineWidth = f > 0.8 ? 22 : 14; g.beginPath(); g.moveTo(x - dy / L * w / 2, y + dx / L * w / 2); g.lineTo(x + dy / L * w / 2, y - dx / L * w / 2); g.stroke(); } g.lineCap = 'round'; }
  const dx = hand[0] - elbow[0], dy = hand[1] - elbow[1], L = Math.hypot(dx, dy), nx = -dy / L * 28, ny = dx / L * 28;
  g.lineWidth = c.long ? 0.01 : 14; g.strokeStyle = c.dark; g.beginPath(); g.moveTo(elbow[0] + nx * 1.4, elbow[1] + ny * 1.4); g.lineTo(elbow[0] - nx * 1.4, elbow[1] - ny * 1.4); g.stroke();
  const bx = lerp(elbow[0], hand[0], 0.8), by = lerp(elbow[1], hand[1], 0.8); g.lineWidth = c.long ? 0.01 : 10; g.strokeStyle = c.trim; g.beginPath(); g.moveTo(bx + nx, by + ny); g.lineTo(bx - nx, by - ny); g.stroke();
  g.beginPath(); g.ellipse(hand[0], hand[1], 38, 34, Math.atan2(dy, dx), 0, 7); fillStroke(g, SKIN, 5);
  if (fist) { g.lineWidth = 3; g.strokeStyle = SKIN_SH; for (let i = -1; i <= 1; i++) { g.beginPath(); g.arc(hand[0] + i * 13 * Math.cos(Math.atan2(dy, dx) + 1.57), hand[1] + i * 13 * Math.sin(Math.atan2(dy, dx) + 1.57), 9, 0, Math.PI); g.stroke(); } }
}

function head(g, o) {
  const f = o.full, cw = 140 + 22 * f, chin = 178 + 8 * f;
  path(g, [[-150, -40], [-152, 40, -cw, 95, -cw + 20, 120], [-60, chin - 10, -25, chin, 0, chin], [25, chin, 60, chin - 10, cw - 20, 120], [cw, 95, 152, 40, 150, -40], [150, -150, -150, -150, -150, -40]]);
  fillStroke(g, SKIN, 6);
  // ears peeking out
  if (!WAVY(o)) for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 152, 40, 20, 32, 0, 0, 7); fillStroke(g, SKIN, 5); }
  // gold stud earrings
  if (o.outfit.hoops) for (const sx of [-1, 1]) { g.beginPath(); g.arc(sx * 158, 96, 19, 0, 7); g.lineWidth = 6; g.strokeStyle = '#D8DEE6'; g.stroke(); }
  else if (WAVY(o)) for (const sx of [-1, 1]) { const x = sx * 156, sw2 = Math.sin(o.t * 3 + sx) * 3; g.fillStyle = '#E2B24C'; g.beginPath(); g.arc(x, 72, 7, 0, 7); g.fill(); g.lineWidth = 3; g.strokeStyle = '#B8862A'; g.beginPath(); g.moveTo(x, 78); g.lineTo(x + sw2, 92); g.stroke();
    g.beginPath(); g.moveTo(x - 16 + sw2, 112); g.quadraticCurveTo(x + sw2, 84, x + 16 + sw2, 112); g.closePath(); fillStroke(g, '#E2B24C', 3, '#8A5E1C'); for (let i = -1; i <= 1; i++) { g.fillStyle = '#C23A4A'; g.beginPath(); g.arc(x + sw2 + i * 10, 118, 4, 0, 7); g.fill(); } }
  else for (const sx of [-1, 1]) { g.beginPath(); g.arc(sx * 156, 72, 8, 0, 7); g.fillStyle = o.outfit.trim; g.fill(); }
  // shadow under the bangs
  g.save(); g.clip(); g.fillStyle = SKIN_SH; g.globalAlpha = 0.5; path(g, [[-160, -60], [-80, -20, 0, -40, 80, -20], [160, -60], [160, -160], [-160, -160]]); g.fill(); g.restore();
}

function blush(g, o) { const a = o.blush ?? 0.35; for (const sx of [-1, 1]) { const gr = g.createRadialGradient(sx * 88, 82, 0, sx * 88, 82, 44); gr.addColorStop(0, BLUSH + a + ')'); gr.addColorStop(1, BLUSH + '0)'); g.fillStyle = gr; g.fillRect(sx * 88 - 50, 30, 100, 100); }
  g.strokeStyle = 'rgba(200,80,90,' + a + ')'; g.lineWidth = 3; for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(sx * (72 + i * 14), 90); g.lineTo(sx * (66 + i * 14), 100); g.stroke(); } }

function eye(g, o, sx, mode, open) {
  const cx = sx * 64, cy = 26, look = (o.look || 0) * sx, ps = o.pupil || 1;
  g.save(); g.translate(cx, cy); if (sx < 0) g.scale(-1, 1);
  if (mode === 'happy') { g.lineWidth = 9; g.strokeStyle = LINE; g.lineCap = 'round'; g.beginPath(); g.moveTo(-40, 8); g.quadraticCurveTo(0, -34, 40, 8); g.stroke(); g.restore(); return; }
  if (mode === 'closed') { g.lineWidth = 8; g.strokeStyle = LINE; g.lineCap = 'round'; g.beginPath(); g.moveTo(-40, 0); g.quadraticCurveTo(0, 22, 40, 0); g.stroke();
    g.lineWidth = 4; for (const k of [-24, -8, 8]) { g.beginPath(); g.moveTo(k + 30, 8); g.lineTo(k + 38, 18); g.stroke(); } g.restore(); return; }
  const lid = clamp01(open);                                   // 1 = wide open, 0.35 = half, 0 = shut
  g.save(); g.beginPath(); g.ellipse(0, 4, 40, 48, 0, 0, 7); g.clip();
  g.fillStyle = '#FFFDFB'; g.fillRect(-45, -50, 90, 110);
  const ig = g.createLinearGradient(0, -40, 0, 46); ig.addColorStop(0, IRIS_B); ig.addColorStop(1, IRIS_A); g.fillStyle = ig;
  g.beginPath(); g.ellipse(-2 + look, 10, 30 * ps, 40 * ps, 0, 0, 7); g.fill(); g.fillStyle = '#1A0A05'; g.beginPath(); g.ellipse(-2 + look, 12, 14 * ps, 20 * ps, 0, 0, 7); g.fill();
  g.fillStyle = '#FFFFFF'; g.beginPath(); g.ellipse(10 + look, -8, 11 * ps, 13 * ps, 0, 0, 7); g.fill(); g.beginPath(); g.arc(-14 + look, 28, 6 * ps, 0, 7); g.fill();
  g.fillStyle = 'rgba(255,220,180,0.55)'; g.beginPath(); g.ellipse(-2, 36, 18, 8, 0, 0, 7); g.fill();
  // upper lid closes from the top
  const ly = lerp(56, -46, lid); g.fillStyle = SKIN; g.fillRect(-46, -60, 92, ly + 60);
  g.restore();
  // lash line + wing, lower lash
  const ly2 = lerp(50, -40, lid);
  g.lineCap = 'round'; g.lineWidth = 10; g.strokeStyle = LINE; g.beginPath(); g.moveTo(-42, ly2 + 14); g.quadraticCurveTo(-5, ly2 - 14, 44, ly2 + 6); g.lineTo(54, ly2 - 4); g.stroke();
  g.lineWidth = 4; g.beginPath(); g.moveTo(-30, 50); g.quadraticCurveTo(0, 58, 32, 46); g.stroke();
  g.restore();
}
const clamp01 = x => Math.min(1, Math.max(0, x));

function brows(g, o, kind) {
  const tilt = { sad: -14, cry: -18, determined: 12, sleepy: -4, shy: -8, shock: -6, suspicious: 10 }[kind] ?? 0, lift = { happy: -8, joy: -10, sad: 2, cry: 0, shock: -26, eat: -8 }[kind] ?? 0;
  g.lineCap = 'round'; g.lineWidth = 9; g.strokeStyle = HAIR;
  for (const sx of [-1, 1]) { const up = kind === 'suspicious' && sx > 0 ? -22 : 0; g.beginPath(); g.moveTo(sx * 24, -44 + lift + tilt + up); g.quadraticCurveTo(sx * 64, -62 + lift + up, sx * 100, -46 + lift - tilt * 0.3 + up); g.stroke(); }
}

function mouth(g, o, kind) {
  g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = LINE; g.lineWidth = 6; const y = 122;
  if (kind === 'joy' || kind === 'happy') { path(g, [[-34, y - 6], [0, y + 46, 34, y - 6], [0, y + 2, -34, y - 6]]); fillStroke(g, '#8E2F3A', 5);
    g.fillStyle = '#E0707A'; g.beginPath(); g.ellipse(0, y + 24, 16, 8, 0, 0, 7); g.fill(); return; }
  if (kind === 'shock') { g.beginPath(); g.ellipse(0, y + 14, 24, 34, 0, 0, 7); fillStroke(g, '#8E2F3A', 5); return; }
  if (kind === 'eat') { const ch = Math.sin(o.t * 14) * 4; g.beginPath(); g.moveTo(-22, y + 4); g.quadraticCurveTo(0, y + 14 + ch, 24, y + 2); g.stroke();
    g.fillStyle = 'rgba(224,169,130,1)'; g.beginPath(); g.ellipse(58, 100, 30 + ch, 26 + ch, 0, 0, 7); g.fill(); g.lineWidth = 3; g.strokeStyle = 'rgba(201,139,102,0.9)'; g.beginPath(); g.arc(58, 100, 28 + ch, 0.2, 1.6); g.stroke();
    g.fillStyle = '#F2D28B'; for (const [x, yy] of [[30, y + 22], [-10, y + 26]]) { g.beginPath(); g.ellipse(x, yy, 5, 3, 0.5, 0, 7); g.fill(); } return; }
  if (kind === 'suspicious') { g.beginPath(); g.moveTo(-24, y + 6); g.quadraticCurveTo(4, y + 4, 26, y - 6); g.stroke(); return; }
  if (kind === 'sleepy') { g.beginPath(); g.ellipse(0, y + 6, 14, 20 + 4 * Math.sin(o.t * 2), 0, 0, 7); fillStroke(g, '#8E2F3A', 5); return; }
  if (kind === 'cry') { g.beginPath(); g.moveTo(-30, y + 12); for (let i = 0; i <= 6; i++) g.lineTo(-30 + i * 10, y + 6 + (i % 2 ? -6 : 4)); g.stroke(); return; }
  if (kind === 'sad') { g.beginPath(); g.moveTo(-24, y + 10); g.quadraticCurveTo(0, y - 6, 24, y + 10); g.stroke(); return; }
  if (kind === 'determined') { g.beginPath(); g.moveTo(-22, y + 2); g.quadraticCurveTo(0, y + 10, 26, y - 2); g.stroke(); return; }
  g.beginPath(); g.moveTo(-26, y); g.quadraticCurveTo(0, y + 18, 26, y); g.stroke();       // smile / shy
  g.lineWidth = 3; g.beginPath(); g.moveTo(-4, 80); g.lineTo(0, 88); g.stroke();
}

function tears(g, o) {
  for (const sx of [-1, 1]) { const x = sx * 70;
    const gr = g.createLinearGradient(0, 70, 0, 190); gr.addColorStop(0, 'rgba(150,205,255,0.85)'); gr.addColorStop(1, 'rgba(150,205,255,0.15)');
    g.fillStyle = gr; path(g, [[x - 10, 66], [x - 14, 130, x - 6, 170, x, 190], [x + 6, 170, x + 14, 130, x + 10, 66]]); g.fill();
    const dy = (o.t * 160 + (sx > 0 ? 60 : 0)) % 150; g.fillStyle = 'rgba(170,215,255,0.9)'; g.beginPath(); g.ellipse(x + sx * 4, 180 + dy, 9, 13, 0, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(170,215,255,0.7)'; for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 64, 70, 34, 9, 0, 0, 7); g.fill(); }
}

function bangs(g, o) {
  const sw = Math.sin(o.t * 1.3) * 3;
  if (WAVY(o)) {
    for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(sx * 128, -100); const N = 18; for (let i = 0; i <= N; i++) { const k = i / N; g.lineTo(sx * (176 + 40 * k) + Math.sin(k * 9 + o.t * 1.6 + sx) * 26 * k, lerp(-60, 420, k)); }
      for (let i = N; i >= 0; i--) { const k = i / N; g.lineTo(sx * (142 + 28 * k) + Math.sin(k * 9 + o.t * 1.6 + sx + 0.6) * 24 * k, lerp(-40, 380, k)); } g.closePath(); fillStroke(g, HAIR, 5);
      g.strokeStyle = HAIR_HI; g.lineWidth = 4; g.beginPath(); for (let i = 2; i <= N - 2; i++) { const k = i / N; g.lineTo(sx * (162 + 34 * k) + Math.sin(k * 9 + o.t * 1.6 + sx + 0.3) * 25 * k, lerp(-50, 400, k)); } g.stroke(); }
    path(g, [[-160, -40], [-185, -200, -60, -258, 0, -250], [60, -258, 185, -200, 160, -40], [150, -70, 120, -95, 92, -104], [60, -112, 24, -140, 6, -176 + sw],
      [-24, -140, -60, -112, -92, -104], [-120, -95, -150, -70, -160, -40]]); fillStroke(g, HAIR, 6);
    g.strokeStyle = HAIR_HI; g.lineWidth = 10; g.lineCap = 'round'; g.beginPath(); g.moveTo(-110, -200); g.quadraticCurveTo(-40, -238, 20, -232); g.stroke(); g.beginPath(); g.moveTo(50, -228); g.quadraticCurveTo(110, -214, 140, -176); g.stroke();
    g.lineWidth = 4; g.strokeStyle = HAIR_SH; for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(sx * 20, -170); g.quadraticCurveTo(sx * 60, -130, sx * 110, -108); g.stroke(); }
    return; }
  // side locks in front of the ears
  for (const sx of [-1, 1]) { path(g, [[sx * 128, -90], [sx * 175, -40, sx * 178, 80, sx * 168 + sw, 190], [sx * 150, 150, sx * 140, 40, sx * 122, -60]]); fillStroke(g, HAIR, 5); }
  // crown and swept fringe: parting on her right, tips stop above the brows
  path(g, [[-160, -40], [-185, -200, -60, -262, 30, -244], [150, -232, 196, -130, 164, -40],
    [150, -90, 130, -110, 112, -118], [104, -96, 92, -84, 76 + sw, -78],
    [70, -110, 50, -130, 20, -136], [10, -110, -10, -92, -34 + sw, -84],
    [-44, -118, -70, -134, -100, -130], [-108, -104, -124, -86, -142, -74], [-150, -60, -156, -50, -160, -40]]);
  fillStroke(g, HAIR, 6);
  g.strokeStyle = HAIR_HI; g.lineWidth = 10; g.lineCap = 'round';
  g.beginPath(); g.moveTo(-100, -205); g.quadraticCurveTo(-20, -236, 70, -214); g.stroke();
  g.lineWidth = 4; g.strokeStyle = HAIR_SH; g.beginPath(); g.moveTo(96, -232); g.quadraticCurveTo(80, -170, 76, -100); g.stroke();
  g.beginPath(); g.moveTo(0, -238); g.quadraticCurveTo(-10, -180, -30, -100); g.stroke();
  // small jasmine flowers by the parting
  for (const [x, y] of [[132, -175], [152, -150], [118, -150]]) { g.fillStyle = '#FFFDF5'; for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(x + Math.cos(i * 1.256) * 9, y + Math.sin(i * 1.256) * 9, 7, 5, i * 1.256, 0, 7); g.fill(); } g.fillStyle = '#F2C94C'; g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); }
}

function bindi(g) { g.fillStyle = '#B3263A'; g.beginPath(); g.arc(0, -42, 7, 0, 7); g.fill(); }

const POSES = {
  down: (o, t) => [['R', [262, 330], [300, 660], [290, 980]], ['L', [-262, 330], [-300, 660], [-290, 980]]],
  phone: (o, t) => [['L', [-262, 330], [-300, 660], [-290, 980]]],
  wipe: (o, t) => [['L', [-262, 330], [-300, 660], [-290, 980]], ['R', [262, 330], [250, 470], [104, 104 + Math.sin(t * 6) * 10]]],
  shy: (o, t) => [['R', [262, 330], [210, 380], [66, 30]], ['L', [-262, 330], [-210, 380], [-66, 30]]],
  cheer: (o, t) => [['R', [262, 320], [330, 90], [300, -140 + Math.sin(t * 8) * 12]], ['L', [-262, 320], [-330, 90], [-300, -140 + Math.cos(t * 8) * 12]]],
  snack: (o, t) => [['L', [-262, 330], [-300, 660], [-290, 980]], ['R', [262, 330], [270, 520], [76, 170 + Math.sin(t * 7) * 8]]],
  plate: (o, t) => [['L', [-262, 330], [-250, 520], [-150, 470]], ['R', [262, 330], [270, 520], [76, 170 + Math.sin(t * 7) * 8]]],
  peek: (o, t) => [['L', [-262, 330], [-300, 660], [-290, 980]], ['R', [262, 330], [300, 160], [150, -70]]],
  fists: (o, t) => [['R', [250, 330], [280, 580], [170, 380]], ['L', [-250, 330], [-280, 580], [-170, 380]]],
};

window.drawLady = (g, o) => {
  const C = CHARS[o.char] || CHARS.lady; ({ SKIN, SKIN_SH, HAIR, HAIR_HI, HAIR_SH, IRIS_A, IRIS_B, BLUSH } = C);
  o = Object.assign({ x: 540, y: 700, s: 1, t: 0, expr: 'smile', pose: 'down', full: 0.6, blush: 0.35, outfit: C.outfit }, o);
  const breathe = Math.sin(o.t * 2.2) * 4;
  g.save(); g.translate(o.x, o.y + breathe); g.scale(o.s, o.s);
  hairBack(g, o); body(g, o); braid(g, o);
  const arms = POSES[o.pose](o, o.t);
  g.save(); g.translate(0, -breathe * 0.5 + Math.sin(o.t * 1.1) * 3); g.rotate(Math.sin(o.t * 0.9) * 0.015 + (o.tilt || 0));
  head(g, o); if (!WAVY(o)) bindi(g);
  const e = o.expr, blink = (o.t % 3.7) < 0.12 ? 0.08 : 1;
  const mode = { happy: 'happy', joy: 'happy', shy: 'happy', sleepy: 'closed', eat: 'happy' }[e] || 'open';
  const open = { sad: 0.82, cry: 0.78, determined: 0.9, suspicious: 0.42 }[e] ?? 1;
  o.look = o.look ?? { suspicious: 16 }[e] ?? 0; o.pupil = o.pupil ?? { shock: 0.55 }[e] ?? 1;
  eye(g, o, -1, mode, open * blink); eye(g, o, 1, mode, open * blink);
  brows(g, o, e); if (e !== 'sleepy') blush(g, Object.assign({}, o, { blush: e === 'shy' ? 0.7 : o.blush }));
  mouth(g, o, e); if (e === 'cry' || o.tears) tears(g, o);
  bangs(g, o);
  if (e === 'sleepy') { g.fillStyle = '#FFFFFF'; g.font = '800 64px Poppins'; g.globalAlpha = 0.9; [['z', 170, -200, 0], ['Z', 220, -270, 0.6], ['Z', 280, -350, 1.2]].forEach(([z, x, y, d]) => { const k = ((o.t + d) % 1.8) / 1.8; g.globalAlpha = Math.sin(k * Math.PI); g.fillText(z, x + k * 20, y - k * 30); }); g.globalAlpha = 1; }
  g.restore();
  for (const [side, sh, el, hand] of arms) arm(g, o, side, sh, el, hand);
  const hand = o.pose === 'snack' || o.pose === 'plate' ? [76, 150 + Math.sin(o.t * 7) * 8] : null;
  if (o.pose === 'plate') { const hp = o.heap ?? 1, dw = 120 * Math.min(1.3, Math.max(0.55, hp)), dh = 60 * hp; g.save(); g.translate(-150, 430); g.scale(o.plate_s || 1, o.plate_s || 1);
    g.beginPath(); g.ellipse(0, 0, 170, 55, 0, 0, 7); fillStroke(g, '#F4F4F2', 6); g.beginPath(); g.ellipse(0, -10, dw, dh, 0, Math.PI, 0); fillStroke(g, '#F2B25C', 5);
    g.fillStyle = '#FFF3D0'; for (let i = 0; i < 26; i++) { g.beginPath(); g.ellipse((-95 + (i * 37) % 190) * dw / 120, -14 - ((i * 23) % 50) * dh / 60, 7, 3, i, 0, 7); g.fill(); } g.fillStyle = '#4E8F5A'; g.beginPath(); g.arc(40 * dw / 120, -10 - 40 * dh / 60, 10, 0, 7); g.fill();
    const pile = ['🍗', '🫓', '🍬', '🍗', '🍛', '🍩', '🍗'], px = [-60, 60, 0, -38, 38, 0, 0], py = [0.3, 0.3, 0.55, 0.72, 0.72, 0.92, 1.1], np = Math.min(pile.length, Math.floor(Math.max(0, hp - 1.2) * 3.6));
    g.font = '84px "Noto Color Emoji"'; g.textAlign = 'center'; g.textBaseline = 'middle'; for (let i = 0; i < np; i++) g.fillText(pile[i], px[i] * dw / 120, -10 - dh * py[i]); g.restore();
    arm(g, o, 'L', [-262, 330], [-250, 520], [-150, 470]); }
  if (hand && o.item === 'leg') { g.font = '130px "Noto Color Emoji"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.save(); g.translate(hand[0] + 20, hand[1] - 40); g.rotate(-0.3); g.font = '100px "Noto Color Emoji"'; g.fillText('🍗', 0, 0); g.restore(); }
  if (hand && o.item === 'samosa') { g.save(); g.translate(hand[0] + 30, hand[1] - 10); g.rotate(0.5); g.scale(0.62, 0.62); path(g, [[0, -80], [75, 55], [-75, 55]]); fillStroke(g, '#E0A448', 6); g.strokeStyle = '#B87A2A'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, -60); g.lineTo(-20, 40); g.stroke(); g.restore(); }
  if (hand && o.item === 'ariselu') { g.save(); g.translate(hand[0] + 10, hand[1] - 30); g.beginPath(); g.arc(0, 0, 52, 0, 7); fillStroke(g, '#7A3E1C', 5); g.fillStyle = '#F4E6C8'; for (let i = 0; i < 14; i++) { g.beginPath(); g.ellipse(Math.cos(i * 2.4) * 34 * ((i % 3) / 3 + 0.3), Math.sin(i * 2.4) * 34 * ((i % 3) / 3 + 0.3), 4, 2.5, i, 0, 7); g.fill(); } g.restore(); }
  if (hand && o.item === 'sakinalu') { g.save(); g.translate(hand[0] + 10, hand[1] - 30); g.lineWidth = 16; g.strokeStyle = '#E9C77E'; g.lineCap = 'round'; g.beginPath(); for (let a = 0; a < 14; a += 0.2) g.lineTo(Math.cos(a) * (8 + a * 3.4), Math.sin(a) * (8 + a * 3.4)); g.stroke(); g.lineWidth = 3; g.strokeStyle = '#B8893A'; g.stroke(); g.restore(); }
  if (hand && o.item === 'bottle') { g.save(); g.translate(hand[0] + 60, hand[1] - 70); g.rotate(0.25); g.beginPath(); g.roundRect(-38, -120, 76, 230, 22); fillStroke(g, 'rgba(120,200,240,0.92)', 5); g.fillStyle = 'rgba(255,255,255,0.55)'; g.fillRect(-24, -100, 12, 180);
    g.beginPath(); g.roundRect(-24, -158, 48, 44, 10); fillStroke(g, '#2E7FC4', 5); g.fillStyle = '#FFFFFF'; g.font = '800 30px Poppins'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('H₂O', 0, 10); g.restore(); }
  if (hand) { g.beginPath(); g.ellipse(hand[0], hand[1] + 20, 40, 34, -0.4, 0, 7); fillStroke(g, SKIN, 5); }
  if (o.pose === 'phone') { const hy = 470 + Math.sin(o.t * 2) * 6;
    arm(g, o, 'R', [262, 330], [300, 660], [170, hy + 40], false);
    g.save(); g.translate(150, hy - 90); g.rotate(-0.12); g.beginPath(); g.roundRect(-70, -120, 140, 240, 22); fillStroke(g, '#2B2B38', 6);
    const sg = g.createLinearGradient(0, -100, 0, 100); sg.addColorStop(0, o.phone_c0 || '#F7B267'); sg.addColorStop(1, o.phone_c1 || '#F25C54'); g.beginPath(); g.roundRect(-58, -106, 116, 212, 14); g.fillStyle = sg; g.fill();
    g.font = '64px "Noto Color Emoji"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.phone_emoji || '🍗', 0, -20); g.fillStyle = '#FFF'; g.font = '800 26px Poppins'; g.fillText(o.phone_text || 'ORDER', 0, 60); g.restore();
    g.beginPath(); g.ellipse(176, hy + 20, 40, 34, -0.5, 0, 7); fillStroke(g, SKIN, 5);
    g.beginPath(); g.ellipse(112, hy - 40, 16, 26, 0.4, 0, 7); fillStroke(g, SKIN, 4); }
  g.restore();
};
})();
