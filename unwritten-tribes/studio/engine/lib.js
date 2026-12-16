// Unwritten Tribes — canvas animation toolkit (deterministic: everything is a function of time)
const W = 1920, H = 1080;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const easeOut = t => 1 - Math.pow(1 - clamp(t), 3);
const easeInOut = t => { t = clamp(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const ramp = (t, a, b) => clamp((t - a) / (b - a));
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

const PAL = {
  ink: '#0d0604', ink2: '#1a0c06', gold: '#EDB66A', goldL: '#FFE9C4', goldD: '#A9592A',
  ochre: '#C9853F', sand: '#E8B57A', sky1: '#1b0d07', red: '#9E2B1E', parch: '#D9BC8C'
};

// ---------- backgrounds ----------
function vgrad(ctx, stops, y0 = 0, y1 = H) {
  const g = ctx.createLinearGradient(0, y0, 0, y1);
  stops.forEach(([o, c]) => g.addColorStop(o, c)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function glow(ctx, x, y, r, color, a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, color); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}
function sun(ctx, x, y, r) {
  glow(ctx, x, y, r * 7, 'rgba(255,150,60,.55)');
  glow(ctx, x, y, r * 3, 'rgba(255,200,120,.7)');
  ctx.save(); ctx.fillStyle = '#FFE7B8'; ctx.shadowColor = '#FFC47A'; ctx.shadowBlur = 60;
  ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.restore();
}
// dune silhouette layer: base y, amplitude, seed; offset for parallax
function dunes(ctx, y, amp, seed, off, color, alpha = 1) {
  const r = rng(seed), f = [r() * .002 + .001, r() * .004 + .002, r() * .008 + .004], p = [r() * 9, r() * 9, r() * 9];
  ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = color; ctx.beginPath(); ctx.moveTo(0, H);
  for (let x = 0; x <= W; x += 8) {
    const X = x + off;
    const yy = y - amp * (Math.sin(X * f[0] + p[0]) * .6 + Math.sin(X * f[1] + p[1]) * .3 + Math.sin(X * f[2] + p[2]) * .1);
    ctx.lineTo(x, yy);
  }
  ctx.lineTo(W, H); ctx.closePath(); ctx.fill(); ctx.restore();
}
function haze(ctx, y, h, color, a) {
  ctx.save(); ctx.globalAlpha = a; const g = ctx.createLinearGradient(0, y - h, 0, y + h);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.5, color); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, y - h, W, 2 * h); ctx.restore();
}
// god rays from a point
function rays(ctx, x, y, t, a = .12, n = 14, color = '255,210,150') {
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const ang = -Math.PI / 2 + (i / (n - 1) - .5) * 2.4 + Math.sin(t * .2 + i) * .02;
    const w = .025 + (i % 3) * .012;
    const g = ctx.createRadialGradient(x, y, 0, x, y, 1600);
    g.addColorStop(0, `rgba(${color},${a * (0.6 + .4 * Math.sin(t * .7 + i * 1.7))})`); g.addColorStop(1, `rgba(${color},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x, y);
    ctx.arc(x, y, 1600, ang - w, ang + w); ctx.closePath(); ctx.fill();
  }
  ctx.restore();
}

// ---------- particles ----------
function dust(ctx, t, seed, n, {color = '255,220,170', size = 2.2, speed = 18, alpha = .5, area = [0, 0, W, H], dir = [1, -.3]} = {}) {
  const r = rng(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const x0 = r() * area[2], y0 = r() * area[3], s = (r() * .8 + .2), ph = r() * 6.28;
    const x = area[0] + ((x0 + t * speed * s * dir[0] + Math.sin(t * .6 + ph) * 12) % area[2] + area[2]) % area[2];
    const y = area[1] + ((y0 + t * speed * s * dir[1] + Math.cos(t * .5 + ph) * 8) % area[3] + area[3]) % area[3];
    const tw = .5 + .5 * Math.sin(t * 2 + ph * 3);
    ctx.fillStyle = `rgba(${color},${alpha * s * tw})`;
    ctx.beginPath(); ctx.arc(x, y, size * s, 0, 7); ctx.fill();
  }
  ctx.restore();
}

// ---------- figures (silhouettes, facing right, feet at y=0, unit height ~ 100*s) ----------
function camel(ctx, x, y, s, phase, color, rider = true, accent = null) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineCap = 'round';
  const bob = Math.sin(phase * 2) * 1.5; ctx.translate(0, bob);
  // legs (two-segment)
  const legs = [[-30, 0], [-18, Math.PI], [26, Math.PI * .5], [36, Math.PI * 1.5]];
  ctx.lineWidth = 7;
  legs.forEach(([lx, o]) => {
    const a = Math.sin(phase + o) * .38, kx = lx + Math.sin(a) * 22, ky = -48 + 24;
    const fx = kx + Math.sin(a * .4 - Math.max(0, Math.sin(phase + o)) * .5) * 22, fy = -bob;
    ctx.beginPath(); ctx.moveTo(lx, -48); ctx.lineTo(kx, ky); ctx.lineTo(fx, fy); ctx.stroke();
  });
  // body + hump
  ctx.beginPath(); ctx.ellipse(2, -62, 48, 21, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(-4, -80, 26, 22, -.1, Math.PI, 0); ctx.fill();
  // neck + head
  const nb = Math.sin(phase * 2 + 1) * 2;
  ctx.beginPath(); ctx.moveTo(36, -72); ctx.quadraticCurveTo(62, -70, 66, -98 + nb); ctx.lineTo(78, -104 + nb);
  ctx.lineTo(84, -97 + nb); ctx.lineTo(70, -92 + nb); ctx.quadraticCurveTo(64, -60, 42, -52); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.ellipse(70, -101 + nb, 13, 6, .15, 0, 7); ctx.fill();
  // tail
  ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-45, -66); ctx.quadraticCurveTo(-54, -55, -50, -42 + Math.sin(phase) * 3); ctx.stroke();
  // saddle cloth / cargo
  if (accent) { ctx.fillStyle = accent; ctx.beginPath(); ctx.moveTo(-28, -64); ctx.lineTo(18, -64); ctx.lineTo(14, -50); ctx.lineTo(-24, -50); ctx.closePath(); ctx.fill(); ctx.fillStyle = color; }
  if (rider) {
    ctx.save(); ctx.translate(-4, -98);
    ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(10, 0); ctx.lineTo(7, -30); ctx.lineTo(-7, -30); ctx.closePath(); ctx.fill(); // torso
    ctx.beginPath(); ctx.arc(0, -38, 7.5, 0, 7); ctx.fill(); // head
    ctx.beginPath(); ctx.ellipse(-1, -44, 10, 6, 0, Math.PI, 0); ctx.fill(); // turban
    ctx.beginPath(); ctx.moveTo(-8, -36); ctx.quadraticCurveTo(-20, -20 + Math.sin(phase * 2) * 3, -18, 2); ctx.lineTo(-10, 0); ctx.fill(); // cloth tail
    ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(6, -24); ctx.lineTo(16, -10); ctx.stroke(); // arm
    ctx.restore();
  } else {
    ctx.beginPath(); ctx.ellipse(-4, -100, 18, 12, 0, 0, 7); ctx.fill(); // cargo bundle
  }
  ctx.restore();
}
function person(ctx, x, y, s, color, sway = 0, turn = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = color;
  ctx.rotate(sway * .03);
  ctx.beginPath(); ctx.moveTo(-14, 0); ctx.lineTo(14, 0); ctx.lineTo(9, -62); ctx.quadraticCurveTo(0, -70, -9, -62); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-12, -58); ctx.quadraticCurveTo(0, -68, 12, -58); ctx.lineTo(10, -50); ctx.lineTo(-10, -50); ctx.fill();
  ctx.beginPath(); ctx.ellipse(turn * 2.5, -76, 8, 9, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(turn * 2.5, -83, 10, 5, 0, Math.PI, 0); ctx.fill();
  if (turn) { ctx.beginPath(); ctx.moveTo(turn * 2.5 + 7 * turn, -78); ctx.lineTo(turn * 2.5 + 11 * turn, -75); ctx.lineTo(turn * 2.5 + 7 * turn, -73); ctx.fill(); }
  ctx.restore();
}

// richer human silhouette. variant: 0 robed man+turban, 1 woman with jar, 2 elder with staff, 3 child, 4 porter with bundle. face: 1 right, -1 left
function figure(ctx, x, y, s, color, variant = 0, face = 1, sway = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (variant === 3 ? .68 : 1) * face, s * (variant === 3 ? .68 : 1)); ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineCap = 'round';
  ctx.rotate(sway * .02);
  const h = variant === 2 ? 96 : 100;
  // robe
  ctx.beginPath(); ctx.moveTo(-15, 0); ctx.quadraticCurveTo(-17, -40, -11, -h * .7); ctx.quadraticCurveTo(0, -h * .76, 11, -h * .7); ctx.quadraticCurveTo(17, -40, 15, 0); ctx.closePath(); ctx.fill();
  // shoulders
  ctx.beginPath(); ctx.ellipse(0, -h * .7, 14, 7, 0, 0, 7); ctx.fill();
  // neck+head (profile nose toward face dir)
  ctx.fillRect(-3, -h * .8, 6, 8);
  ctx.beginPath(); ctx.ellipse(1.5, -h * .86, 6.5, 7.5, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(7, -h * .87); ctx.lineTo(10, -h * .84); ctx.lineTo(7, -h * .82); ctx.fill();
  if (variant === 0 || variant === 4) { ctx.beginPath(); ctx.ellipse(0, -h * .92, 9, 5.5, 0, Math.PI, 0); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, -h * .915, 9.5, 3, 0, 0, 7); ctx.fill(); }
  if (variant === 1) { // headwrap + jar
    ctx.beginPath(); ctx.ellipse(-1, -h * .91, 8, 6, -.2, Math.PI, 0); ctx.fill();
    ctx.beginPath(); ctx.ellipse(0, -h * 1.0, 9, 8, 0, 0, 7); ctx.fill(); ctx.fillRect(-3, -h * 1.1, 6, 6);
    ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(8, -h * .68); ctx.quadraticCurveTo(14, -h * .85, 6, -h * 1.0); ctx.stroke();
  }
  if (variant === 2) { ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(14, 0); ctx.lineTo(18, -h * 1.02); ctx.stroke(); ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(8, -h * .66); ctx.lineTo(17, -h * .6); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -h * .92, 8, 5, 0, Math.PI, 0); ctx.fill(); }
  if (variant === 3) { ctx.beginPath(); ctx.arc(0, -h * .9, 5, Math.PI, 0); ctx.fill(); }
  if (variant === 4) { ctx.beginPath(); ctx.ellipse(-14, -h * .62, 13, 16, .2, 0, 7); ctx.fill(); }
  ctx.restore();
}
// Cairo skyline: domes + minarets
function cairo(ctx, x, base, s, color, seed = 3) {
  const r = rng(seed); ctx.save(); ctx.translate(x, base); ctx.scale(s, s); ctx.fillStyle = color;
  let cx = -900;
  while (cx < 900) {
    const k = r();
    if (k < .25) { // minaret
      const h = 260 + r() * 160;
      ctx.fillRect(cx, -h, 22, h); ctx.fillRect(cx - 6, -h * .62, 34, 8); ctx.fillRect(cx - 5, -h * .85, 32, 7);
      ctx.beginPath(); ctx.moveTo(cx - 2, -h); ctx.lineTo(cx + 11, -h - 46); ctx.lineTo(cx + 24, -h); ctx.fill();
      ctx.beginPath(); ctx.arc(cx + 11, -h - 52, 4, 0, 7); ctx.fill(); cx += 40 + r() * 40;
    } else if (k < .5) { // domed building
      const w = 120 + r() * 120, h = 90 + r() * 80;
      ctx.fillRect(cx, -h, w, h); ctx.beginPath(); ctx.ellipse(cx + w / 2, -h, w * .36, w * .42, 0, Math.PI, 0); ctx.fill();
      ctx.beginPath(); ctx.moveTo(cx + w / 2 - 3, -h - w * .42); ctx.lineTo(cx + w / 2, -h - w * .42 - 26); ctx.lineTo(cx + w / 2 + 3, -h - w * .42); ctx.fill();
      cx += w + 10;
    } else { // flat houses
      const w = 60 + r() * 90, h = 50 + r() * 110; ctx.fillRect(cx, -h, w, h);
      if (r() < .5) ctx.fillRect(cx + w * .2, -h - 14, w * .3, 14); cx += w + 4;
    }
  }
  ctx.fillRect(-1000, -40, 2000, 60); ctx.restore();
}
// city gate with towers
function gate(ctx, x, base, s, color) {
  ctx.save(); ctx.translate(x, base); ctx.scale(s, s); ctx.fillStyle = color;
  ctx.beginPath(); ctx.rect(-260, -360, 140, 360); ctx.rect(120, -360, 140, 360); ctx.fill();
  for (let i = 0; i < 4; i++) { ctx.fillRect(-260 + i * 38, -390, 24, 30); ctx.fillRect(120 + i * 38, -390, 24, 30); }
  ctx.beginPath(); ctx.moveTo(-120, -300); ctx.lineTo(120, -300); ctx.lineTo(120, 0); ctx.lineTo(80, 0); ctx.lineTo(80, -150);
  ctx.arc(0, -150, 80, 0, Math.PI, true); ctx.lineTo(-80, 0); ctx.lineTo(-120, 0); ctx.closePath(); ctx.fill();
  for (let i = 0; i < 6; i++) ctx.fillRect(-120 + i * 42, -328, 26, 28);
  ctx.restore();
}

// ---------- text ----------
function title(ctx, text, x, y, size, t, {font = 'Cinzel', color = null, spacing = .08, alpha = 1, weight = 700, italic = false, shadow = true} = {}) {
  ctx.save(); ctx.globalAlpha = alpha * clamp(t); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = `${italic ? 'italic ' : ''}${weight} ${size}px ${font}`;
  ctx.letterSpacing = `${(spacing + (1 - easeOut(t)) * .25) * size}px`;
  if (!color) { const g = ctx.createLinearGradient(0, y - size / 2, 0, y + size / 2); g.addColorStop(0, PAL.goldL); g.addColorStop(.55, PAL.gold); g.addColorStop(1, PAL.goldD); ctx.fillStyle = g; }
  else ctx.fillStyle = color;
  if (shadow) { ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 4; }
  ctx.fillText(text, x, y); ctx.restore();
}
function caption(ctx, text, t) { // small archival label bottom-left
  const a = smooth(t * 3) * (1 - smooth((t - .85) * 6));
  ctx.save(); ctx.globalAlpha = a; ctx.font = 'italic 600 34px Cormorant'; ctx.fillStyle = '#F2DDB8'; ctx.letterSpacing = '1px';
  ctx.shadowColor = '#000'; ctx.shadowBlur = 12; ctx.fillText(text, 120, H - 120);
  ctx.fillStyle = PAL.gold; ctx.fillRect(120, H - 160, 60 * smooth(t * 3), 2); ctx.restore();
}

// ---------- post ----------
const GRAIN = [];
function initGrain() {
  for (let k = 0; k < 6; k++) {
    const c = document.createElement('canvas'); c.width = W / 2; c.height = H / 2; const x = c.getContext('2d');
    const d = x.createImageData(c.width, c.height), r = rng(k * 99 + 1);
    for (let i = 0; i < d.data.length; i += 4) { const v = r() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    x.putImageData(d, 0, 0); GRAIN.push(c);
  }
}
function post(ctx, frame, {grain = .07, vignette = .75, fade = 0} = {}) {
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = grain;
  ctx.drawImage(GRAIN[frame % GRAIN.length], 0, 0, W, H); ctx.restore();
  const g = ctx.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * 1.05);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${vignette})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (fade > 0) { ctx.fillStyle = `rgba(0,0,0,${fade})`; ctx.fillRect(0, 0, W, H); }
}
// camera: slow push/pan helper
function cam(ctx, zoom, cx = W / 2, cy = H / 2, dx = 0, dy = 0) {
  ctx.translate(cx + dx, cy + dy); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy);
}

// ---------- more figures ----------
function horse(ctx, x, y, s, phase, color, rider = true) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineCap = 'round';
  const bob = Math.sin(phase * 2) * 1.2; ctx.translate(0, bob);
  ctx.lineWidth = 6;
  [[-28, 0], [-20, Math.PI], [24, Math.PI * .5], [32, Math.PI * 1.5]].forEach(([lx, o]) => {
    const a = Math.sin(phase + o) * .3; const kx = lx + Math.sin(a) * 16, ky = -30;
    ctx.beginPath(); ctx.moveTo(lx, -52); ctx.lineTo(kx, ky); ctx.lineTo(kx + Math.sin(a * .5) * 14, -bob); ctx.stroke();
  });
  ctx.beginPath(); ctx.ellipse(2, -64, 40, 17, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(30, -72); ctx.quadraticCurveTo(44, -96, 52, -108); ctx.lineTo(66, -100); ctx.lineTo(64, -92); ctx.lineTo(54, -94); ctx.quadraticCurveTo(46, -76, 40, -56); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(50, -108); ctx.lineTo(48, -118); ctx.lineTo(56, -110); ctx.fill();
  ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-38, -70); ctx.quadraticCurveTo(-56, -60, -50, -36 + Math.sin(phase) * 4); ctx.stroke();
  if (rider) {
    ctx.save(); ctx.translate(0, -80);
    ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(10, 0); ctx.lineTo(7, -32); ctx.lineTo(-7, -32); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.arc(0, -40, 7.5, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, -46, 10, 6, 0, Math.PI, 0); ctx.fill();
    ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-6, 10); ctx.lineTo(16, -92); ctx.stroke(); // spear
    ctx.beginPath(); ctx.moveTo(16, -92); ctx.lineTo(13, -80); ctx.lineTo(20, -82); ctx.fill();
    ctx.beginPath(); ctx.ellipse(-12, -16, 9, 15, 0, 0, 7); ctx.fill(); // shield
    ctx.restore();
  }
  ctx.restore();
}
function boat(ctx, x, y, s, color, phase = 0) {
  ctx.save(); ctx.translate(x, y + Math.sin(phase) * 3); ctx.rotate(Math.sin(phase * .8) * .03); ctx.scale(s, s); ctx.fillStyle = color;
  ctx.beginPath(); ctx.moveTo(-90, -10); ctx.quadraticCurveTo(0, 22, 95, -16); ctx.lineTo(80, -2); ctx.quadraticCurveTo(0, 18, -78, 2); ctx.closePath(); ctx.fill();
  ctx.fillRect(-3, -120, 5, 112);
  ctx.beginPath(); ctx.moveTo(2, -116); ctx.quadraticCurveTo(52, -70, 48, -16); ctx.lineTo(4, -16); ctx.closePath(); ctx.fill();
  for (let i = -3; i <= 3; i++) if (i) { ctx.beginPath(); ctx.arc(i * 18, -14, 5, 0, 7); ctx.fill(); }
  ctx.restore();
}
function candle(ctx, x, y, s, t, seed = 1) {
  const f = 1 + .08 * Math.sin(t * 17 + seed) + .05 * Math.sin(t * 31 + seed * 2);
  glow(ctx, x, y - 40 * s, 420 * s * f, 'rgba(255,160,70,.45)');
  glow(ctx, x, y - 40 * s, 120 * s * f, 'rgba(255,210,140,.7)');
  ctx.save(); ctx.fillStyle = '#2a140a'; ctx.fillRect(x - 9 * s, y - 30 * s, 18 * s, 60 * s);
  ctx.translate(x + Math.sin(t * 9 + seed) * 1.5 * s, y - 32 * s); ctx.scale(s, s * f);
  const g = ctx.createRadialGradient(0, -12, 1, 0, -10, 16); g.addColorStop(0, '#FFF6D8'); g.addColorStop(.5, '#FFC860'); g.addColorStop(1, 'rgba(255,120,30,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, -32); ctx.quadraticCurveTo(9, -10, 0, 0); ctx.quadraticCurveTo(-9, -10, 0, -32); ctx.fill(); ctx.restore();
}
function ease2(t) { return easeInOut(t); }
