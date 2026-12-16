// EP01 scenes. Each scene: (ctx, t, d, T) with t = local seconds, d = scene duration, T = global time.
const SCENES = {};

// 1. Caravan approaching the gates of Cairo at dusk
SCENES.gates = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#120a12'], [.38, '#5a2a1a'], [.62, '#c8692c'], [.72, '#f0a050'], [1, '#2a1408']]);
  ctx.save(); cam(ctx, 1 + .08 * easeInOut(p), W * .62, H * .62);
  sun(ctx, 1240, 700, 46);
  rays(ctx, 1240, 700, t, .07);
  cairo(ctx, 1200, 760, .55, 'rgba(60,24,12,.75)', 7);
  haze(ctx, 740, 60, 'rgba(255,170,90,1)', .35);
  dunes(ctx, 800, 30, 11, t * 4, '#4a2312');
  gate(ctx, 1360, 820, .62, '#2a110a');
  haze(ctx, 820, 50, 'rgba(240,150,80,1)', .25);
  dunes(ctx, 860, 24, 21, t * 8, '#2b1309');
  // caravan line walking toward gate (right)
  for (let i = 0; i < 9; i++) {
    const x = -160 + i * 175 + t * 46, y = 872 - i * 3;
    if (x > 1260) continue;
    camel(ctx, x, y, .82, t * 3.2 + i * 1.3, '#1d0c06', i % 3 !== 1, i % 2 ? '#5a2a10' : null);
  }
  dust(ctx, t, 5, 70, {alpha: .35, speed: 14, dir: [1, -.15]});
  // foreground camel passing close
  camel(ctx, -360 + t * 120, 1130, 3.4, t * 2.4, '#0b0503', true, '#3d1a0a');
  dunes(ctx, 1040, 30, 31, t * 30, '#0b0503');
  ctx.restore();
  post(ctx, FRAME, {fade: 1 - smooth(t / 1.4)});
};

// 2. Gold pouring onto a merchant's scale; it tips
SCENES.scales = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#0c0504'], [.6, '#2a1209'], [1, '#120705']]);
  glow(ctx, W / 2, 380, 900, 'rgba(255,150,60,.35)');
  ctx.save(); cam(ctx, 1.05 + .12 * easeInOut(p), W / 2, 520);
  // lantern light shafts
  rays(ctx, W / 2, -200, t, .05, 9);
  const tilt = .05 + .32 * easeInOut(ramp(t, 1.2, d - 1)) + Math.sin(t * 3) * .006 * (1 - p);
  const px = W / 2, py = 330, arm = 430;
  ctx.fillStyle = '#100604'; ctx.strokeStyle = '#100604';
  // post + base
  ctx.fillRect(px - 14, py, 28, 620); ctx.beginPath(); ctx.ellipse(px, 950, 240, 34, 0, 0, 7); ctx.fill();
  ctx.save(); ctx.translate(px, py); ctx.rotate(tilt);
  const beam = ctx.createLinearGradient(-arm, 0, arm, 0);
  beam.addColorStop(0, '#3a1a0a'); beam.addColorStop(.5, '#D99A50'); beam.addColorStop(1, '#3a1a0a');
  ctx.fillStyle = beam; ctx.fillRect(-arm, -9, arm * 2, 18); ctx.restore();
  ctx.fillStyle = '#E8B57A'; ctx.beginPath(); ctx.arc(px, py, 16, 0, 7); ctx.fill();
  // pans hang vertically from beam ends
  const ends = [-1, 1].map(sg => [px + Math.cos(tilt) * arm * sg, py + Math.sin(tilt) * arm * sg]);
  ends.forEach(([ex, ey], k) => {
    const panY = ey + 300;
    ctx.strokeStyle = 'rgba(230,170,100,.7)'; ctx.lineWidth = 2.5;
    [-110, 0, 110].forEach(o => { ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex + o, panY); ctx.stroke(); });
    const g = ctx.createLinearGradient(0, panY, 0, panY + 50); g.addColorStop(0, '#E0A458'); g.addColorStop(1, '#5a2a10');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(ex - 130, panY); ctx.quadraticCurveTo(ex, panY + 90, ex + 130, panY); ctx.closePath(); ctx.fill();
    if (k === 1) { // gold heap grows
      const h = 10 + 70 * easeOut(ramp(t, .5, d - 1));
      const hg = ctx.createRadialGradient(ex, panY - h * .3, 4, ex, panY, 140);
      hg.addColorStop(0, '#FFF0C0'); hg.addColorStop(.4, '#F2BE5C'); hg.addColorStop(1, '#8A4A14');
      ctx.fillStyle = hg; ctx.beginPath(); ctx.moveTo(ex - 120, panY + 2); ctx.quadraticCurveTo(ex, panY - h * 2, ex + 120, panY + 2); ctx.fill();
      // falling gold dust stream
      const r = rng(77); ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (let i = 0; i < 260; i++) {
        const ph = r(), sp = 700 + r() * 500, xo = (r() - .5) * 60 * (1 + r());
        const yy = ((ph * 900 + t * sp) % 900) - 300;
        if (yy > panY - h * .8 - 20) continue;
        ctx.fillStyle = `rgba(255,${200 + r() * 50 | 0},${110 + r() * 60 | 0},${.5 + r() * .5})`;
        ctx.fillRect(ex + xo * (yy + 300) / 900, yy, 2.2, 6 + r() * 8);
      }
      ctx.restore();
      glow(ctx, ex, panY - h * .4, 260, 'rgba(255,200,110,.45)');
    }
  });
  dust(ctx, t, 8, 90, {alpha: .45, speed: 10, size: 2.6});
  ctx.restore();
  post(ctx, FRAME, {vignette: .85});
};

// 3. Cairo street: people turn toward the newcomer
SCENES.market = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#2a1410'], [.5, '#a5532a'], [.75, '#e19450'], [1, '#2a1208']]);
  ctx.save(); cam(ctx, 1.04 + .05 * p, W / 2, H * .6, -60 * easeInOut(p));
  glow(ctx, 1500, 620, 700, 'rgba(255,190,110,.5)');
  cairo(ctx, 960, 700, .9, 'rgba(70,28,14,.85)', 12);
  haze(ctx, 700, 80, 'rgba(250,170,100,1)', .3);
  cairo(ctx, 900, 820, 1.25, '#2b120a', 44);
  // crowd
  const r = rng(5);
  for (let i = 0; i < 22; i++) {
    const x = 40 + i * 66 + r() * 30, depth = r(), y = 900 + depth * 70, s = 1.2 + depth * .9;
    const turnAt = .8 + r() * 1.6, turn = easeOut(ramp(t, turnAt, turnAt + .6));
    figure(ctx, x, y, s, depth > .5 ? '#0d0503' : '#1c0b06', i * 7 % 5, turn > .5 ? 1 : -1, Math.sin(t * 1.3 + i) * (1 - turn));
  }
  // caravan arriving on the right, backlit
  camel(ctx, 1500 + 30 * (1 - easeOut(p)), 960, 1.9, t * 1.2, '#0a0402', true, '#4a1e0a');
  dust(ctx, t, 9, 60, {alpha: .35, speed: 8});
  ctx.restore();
  post(ctx, FRAME);
};

// King silhouette on throne (used by throne + reveal)
function king(ctx, x, y, s, light, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const body = '#0a0402', thr = '#1a0b05';
  glow(ctx, 0, -430, 620, `rgba(225,110,40,${.35 + .45 * light})`);
  glow(ctx, 0, -520, 280, `rgba(255,190,110,${.2 + .45 * light})`);
  // throne: tall back with pointed arch + finials, armrests
  ctx.fillStyle = thr;
  ctx.beginPath(); ctx.moveTo(-150, -230); ctx.lineTo(-150, -560); ctx.quadraticCurveTo(-120, -650, 0, -700); ctx.quadraticCurveTo(120, -650, 150, -560); ctx.lineTo(150, -230); ctx.closePath(); ctx.fill();
  [-150, 150].forEach(px => { ctx.fillRect(px - 12, -600, 24, 600); ctx.beginPath(); ctx.arc(px, -614, 18, 0, 7); ctx.fill(); });
  ctx.beginPath(); ctx.arc(0, -712, 14, 0, 7); ctx.fill();
  ctx.fillRect(-250, -250, 120, 26); ctx.fillRect(130, -250, 120, 26);
  ctx.fillRect(-240, -230, 20, 230); ctx.fillRect(220, -230, 20, 230);
  // seated body: robe over knees, broad shoulders
  ctx.fillStyle = body;
  ctx.beginPath();
  ctx.moveTo(-230, 0); ctx.quadraticCurveTo(-240, -150, -175, -215);      // left knee/robe
  ctx.quadraticCurveTo(-150, -300, -140, -380);                             // left flank up to arm
  ctx.quadraticCurveTo(-135, -430, -60, -440);                               // left shoulder
  ctx.lineTo(60, -440); ctx.quadraticCurveTo(135, -430, 140, -380);          // right shoulder
  ctx.quadraticCurveTo(150, -300, 175, -215); ctx.quadraticCurveTo(240, -150, 230, 0); ctx.closePath(); ctx.fill();
  // sleeves resting on armrests
  ctx.beginPath(); ctx.moveTo(-140, -400); ctx.quadraticCurveTo(-215, -330, -225, -255); ctx.lineTo(-150, -250); ctx.quadraticCurveTo(-140, -310, -110, -350); ctx.fill();
  // neck + head
  ctx.fillRect(-20, -470, 40, 40);
  ctx.beginPath(); ctx.ellipse(0, -500, 40, 50, 0, 0, 7); ctx.fill();
  // crown (Catalan Atlas style: band + three fleurons)
  ctx.beginPath(); ctx.moveTo(-44, -528); ctx.lineTo(-46, -566); ctx.lineTo(-30, -552); ctx.lineTo(-16, -588); ctx.lineTo(0, -560); ctx.lineTo(16, -588); ctx.lineTo(30, -552); ctx.lineTo(46, -566); ctx.lineTo(44, -528); ctx.closePath();
  const cg = ctx.createLinearGradient(0, -590, 0, -528); cg.addColorStop(0, `rgba(255,225,160,${.25 + .75 * light})`); cg.addColorStop(1, `rgba(170,85,30,${.3 + .7 * light})`);
  ctx.fillStyle = cg; ctx.fill();
  // right arm raised holding scepter (image right)
  ctx.fillStyle = body;
  ctx.beginPath(); ctx.moveTo(130, -410); ctx.quadraticCurveTo(205, -380, 215, -320); ctx.lineTo(190, -300); ctx.quadraticCurveTo(170, -340, 120, -350); ctx.fill();
  ctx.fillRect(196, -560, 11, 470); ctx.beginPath(); ctx.arc(201, -574, 17, 0, 7); ctx.fill();
  // left hand holds the gold nugget forward (Catalan Atlas motif)
  ctx.beginPath(); ctx.moveTo(-120, -360); ctx.quadraticCurveTo(-80, -300, -40, -300); ctx.lineTo(-40, -322); ctx.quadraticCurveTo(-80, -330, -105, -385); ctx.fill();
  const pulse = .7 + .3 * Math.sin(t * 2.2);
  glow(ctx, -30, -318, 140, `rgba(255,200,100,${.6 * pulse})`);
  ctx.fillStyle = '#FFE3A0'; ctx.shadowColor = '#FFC060'; ctx.shadowBlur = 34;
  ctx.beginPath(); ctx.ellipse(-28, -318, 21, 17, .3, 0, 7); ctx.fill(); ctx.shadowBlur = 0;
  // rim light on top contours only
  if (light > 0) {
    ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,200,130,${.8 * light})`; ctx.lineWidth = 4; ctx.shadowColor = '#ffb060'; ctx.shadowBlur = 16;
    ctx.beginPath(); ctx.ellipse(0, -500, 40, 50, 0, -2.6, -.5); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-140, -380); ctx.quadraticCurveTo(-135, -430, -60, -440); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(60, -440); ctx.quadraticCurveTo(135, -430, 140, -380); ctx.stroke();
    ctx.globalAlpha = .6; ctx.beginPath(); ctx.moveTo(-150, -560); ctx.quadraticCurveTo(-120, -650, 0, -700); ctx.quadraticCurveTo(120, -650, 150, -560); ctx.stroke();
  }
  ctx.restore();
}

// 4. Dark throne room, the question
SCENES.throne = (ctx, t, d) => {
  const p = t / d;
  ctx.fillStyle = '#070302'; ctx.fillRect(0, 0, W, H);
  glow(ctx, W / 2, 380, 700, 'rgba(150,60,20,.35)');
  ctx.save(); cam(ctx, 1 + .1 * easeInOut(p), W / 2, 520);
  // pillars
  [-1, 1].forEach(sg => { ctx.fillStyle = '#0f0603'; ctx.fillRect(W / 2 + sg * 620 - 50, 0, 100, H); });
  rays(ctx, W / 2 + 400, -100, t, .045, 7);
  king(ctx, W / 2, 1110, 1.05, .3 + .1 * Math.sin(t * .8), t);
  dust(ctx, t, 31, 80, {alpha: .4, speed: 6, size: 2});
  ctx.restore();
  const qa = smooth(ramp(t, 1.6, 2.6)) * (1 - smooth(ramp(t, d - 2.2, d - 1.4)));
  title(ctx, 'WHO WAS HE?', W / 2, 190, 92, qa, {spacing: .14});
  post(ctx, FRAME, {vignette: .9, fade: smooth(ramp(t, d - 1.4, d))});
};

// 5. Reveal: light sweeps, name card
SCENES.reveal = (ctx, t, d) => {
  const p = t / d, L = easeInOut(ramp(t, .2, 2.6));
  vgrad(ctx, [[0, '#0a0403'], [1, '#1d0b05']]);
  glow(ctx, W / 2, 420, 950, `rgba(255,160,70,${.2 + .35 * L})`);
  rays(ctx, W / 2, 250, t, .09 * L, 16);
  ctx.save(); cam(ctx, 1.12 - .06 * easeOut(p), W / 2, 560);
  king(ctx, W / 2, 860, .86, .3 + .7 * L, t);
  dust(ctx, t, 41, 120, {alpha: .55 * L, speed: 7, size: 2.4});
  ctx.restore();
  // dark band for legibility
  const tg = ctx.createLinearGradient(0, H - 380, 0, H); tg.addColorStop(0, 'rgba(0,0,0,0)'); tg.addColorStop(.5, 'rgba(0,0,0,.75)'); tg.addColorStop(1, 'rgba(0,0,0,.9)');
  ctx.fillStyle = tg; ctx.fillRect(0, H - 380, W, 380);
  if (NARROW()) { title(ctx, 'MANSA', W / 2, H - 260, 96, ramp(t, 1.4, 3.0), {spacing: .12}); title(ctx, 'MUSA', W / 2, H - 160, 96, ramp(t, 1.6, 3.2), {spacing: .12}); }
  else { title(ctx, 'MANSA MUSA', W / 2, H - 205, 120, ramp(t, 1.4, 3.0), {spacing: .12});
  title(ctx, 'RULER OF THE MALI EMPIRE  ·  c. 1312 – 1337', W / 2, H - 110, 30, ramp(t, 2.4, 3.8), {color: '#E9CFA4', spacing: .3, shadow: false}); }
  post(ctx, FRAME, {fade: 1 - smooth(t / .8) + smooth(ramp(t, d - .6, d))});
};

// ---------- map ----------
const MAP = {lon0: -20, lon1: 50, lat0: 3, lat1: 42.4};
const prj = (lon, lat) => [(lon - MAP.lon0) / (MAP.lon1 - MAP.lon0) * W, (MAP.lat1 - lat) / (MAP.lat1 - MAP.lat0) * H];
const AFRICA = [[47.4,2],[9.9,2],[9.5,3.9],[8.7,4.5],[7.1,4.4],[6.1,4.3],[5.4,5.3],[4.5,6.3],[3.4,6.4],[2.3,6.3],[1.2,6.1],[0,5.6],[-1.2,5.1],[-2.1,4.8],[-3.4,5.1],[-5,5.1],[-7.5,4.4],[-8.5,4.7],[-10.2,6.2],[-11.4,6.9],[-12.5,7.6],[-13.2,8.5],[-13.3,9.5],[-14.6,10.6],[-15.4,11.5],[-16.7,12.4],[-16.8,13.4],[-17.2,14.4],[-17.5,14.75],[-16.9,15.5],[-16.5,16.2],[-16.3,17.5],[-16.1,19],[-16.5,20.3],[-17.05,20.8],[-16.9,21.6],[-16.2,22.6],[-15.8,23.8],[-14.9,24.4],[-14.4,25.7],[-13.6,26.6],[-12.9,27.9],[-11.4,28.1],[-10.1,29.3],[-9.6,30.4],[-9.8,31.3],[-9.3,32.5],[-8.5,33.3],[-7.4,33.8],[-6.8,34.1],[-6.3,35.1],[-5.9,35.8],[-5.3,35.9],[-4.3,35.2],[-2.9,35.3],[-2.1,35.1],[-1.2,35.7],[0.1,35.9],[1.4,36.5],[3.1,36.8],[4.8,36.9],[6.4,37.1],[8.2,36.9],[9.8,37.3],[10.3,36.7],[11.1,37.1],[10.5,36.2],[11.1,35.2],[10.5,34.6],[10.1,34.1],[11.2,33.4],[12.4,32.8],[13.2,32.9],[15.2,32.3],[15.7,31.4],[17.6,30.9],[19,30.3],[20,30.9],[20.1,32.2],[21.5,32.8],[23,32.6],[24.9,31.9],[25.2,31.6],[27.4,31.4],[29.9,31.2],[31.5,31.5],[32.3,31.3],[32.6,30],[32.7,29.6],[33.4,28.2],[34.1,26.8],[35,24.8],[35.8,23.9],[36.7,22.2],[37.2,21],[37.4,19.2],[38.5,18],[39.3,15.9],[40.3,14.9],[41.7,13.4],[43.1,12.6],[43.4,11.6],[44.6,10.4],[46.6,10.8],[48,11.2],[49.7,11.5],[51.2,11.9],[51,10.4],[50.8,9.4],[49.8,7.4],[48.6,5.3],[47.8,4]];
const LEVANT = [[32.3,31.3],[32.6,30],[33.6,28.2],[34.2,27.8],[34.6,28.3],[34.9,29.5],[35.7,27.5],[36.6,25.8],[38,24],[39.1,22],[39.6,20.4],[40.6,19],[41.4,17.5],[42.3,16.4],[42.8,14.8],[43.3,13.3],[43.5,12.7],[45,13],[47,13.6],[48.7,14],[51,15],[51,43],[41.5,43],[41,41.4],[35,42],[31,41.1],[29.1,41.2],[27,40.6],[26.2,40.1],[26.4,39.4],[26.3,38.3],[27.5,37.2],[29.1,36.6],[30.6,36.8],[32.5,36.1],[34,36.2],[35.2,36.6],[36.2,36.6],[35.9,35.4],[35.5,34],[34.9,32.8],[34.2,31.3]];
const IBERIA = [[-8.9,43],[-8.9,42.1],[-8.8,41],[-8.9,40.2],[-9.4,39.4],[-9.2,38.7],[-8.8,38],[-8.9,37],[-8,37],[-7.4,37.2],[-6.3,36.8],[-5.6,36],[-4.4,36.7],[-2.1,36.7],[-1.3,37.6],[-0.7,37.6],[0.2,38.8],[-0.3,39.5],[0.9,41],[3.2,41.9],[3.3,43]];
const ITALY = [[10.5,43],[11.7,42.1],[12.6,41.4],[13.6,41.2],[14.6,40.6],[15.6,40.1],[15.7,39],[15.6,38.2],[16.1,37.9],[16.6,38.4],[17.1,39],[17.2,39.4],[16.5,39.7],[16.9,40.4],[18.5,40.1],[18.4,40.4],[17.2,41],[16,41.4],[15.2,41.9],[14.3,43]];
const SICILY = [[12.4,37.8],[13.3,38.2],[15.6,38.3],[15.1,37.3],[15.2,36.7],[14.3,37],[12.6,37.6]];
const BALKANS = [[19.2,43],[19.5,41.9],[19.4,41],[19.9,40],[20.7,39.1],[21.1,38.4],[21.7,37.5],[21.9,36.8],[22.5,36.4],[23,37],[22.8,37.6],[23.2,38],[24,38.2],[23,39],[22.6,40.2],[23.7,40.2],[24.3,40.9],[26,40.8],[26.6,41.3],[28,41.6],[28.6,43]];
const SARDINIA = [[8.4,41],[9.6,41.1],[9.8,40],[9.5,39.1],[8.5,39],[8.4,40]];
const CRETE = [[23.5,35.3],[24.5,35.4],[26.3,35.1],[25,35],[23.6,35.2]];
const LANDS = [AFRICA, LEVANT, IBERIA, ITALY, SICILY, BALKANS, SARDINIA, CRETE];
const MALI = [[-16.6,12.8],[-16.2,15.4],[-14,16.4],[-11.5,17.4],[-8.5,19.4],[-5,19.9],[-2,19],[0.5,17.9],[2.6,16],[2.4,13.6],[0,12.6],[-2.5,11.6],[-5.5,10.4],[-8.5,9.2],[-11.5,10.2],[-14.5,11.6]];
const NIGER = [[-10.7,9.1],[-9.6,10.6],[-8,12.6],[-6.3,13.4],[-4.2,14.5],[-3.6,15.7],[-3,16.7],[-1.5,16.9],[0,16.3],[1.2,15],[2.1,13.5],[3.4,11.9],[4.8,9.1],[6.7,7.8],[6.4,5.6],[6.2,4.6]];
let PARCH = null;
function parchment() {
  if (PARCH) return PARCH;
  const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
  x.fillStyle = '#cdb084'; x.fillRect(0, 0, W, H);
  const r = rng(4);
  for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(${90 + r() * 60 | 0},${50 + r() * 40 | 0},20,${r() * .05})`; x.beginPath(); x.arc(r() * W, r() * H, 4 + r() * 70, 0, 7); x.fill(); }
  // sea engraving lines
  x.strokeStyle = 'rgba(90,55,25,.10)'; x.lineWidth = 1.2;
  for (let y = 10; y < H; y += 14) { x.beginPath(); for (let X = 0; X <= W; X += 20) x.lineTo(X, y + Math.sin(X * .01 + y) * 2); x.stroke(); }
  const g = x.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * 1.1); g.addColorStop(0, 'rgba(60,25,5,0)'); g.addColorStop(1, 'rgba(60,25,5,.8)');
  x.fillStyle = g; x.fillRect(0, 0, W, H); PARCH = c; return c;
}
// smooth closed/open path through projected points (quadratic midpoints)
function poly(ctx, pts, close = true) {
  const P = pts.map(q => prj(...q)); ctx.beginPath();
  if (!close) { ctx.moveTo(...P[0]); for (let i = 1; i < P.length - 1; i++) { const m = [(P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2]; ctx.quadraticCurveTo(P[i][0], P[i][1], m[0], m[1]); } ctx.lineTo(...P[P.length - 1]); return; }
  const n = P.length, mid = i => [(P[i % n][0] + P[(i + 1) % n][0]) / 2, (P[i % n][1] + P[(i + 1) % n][1]) / 2];
  ctx.moveTo(...mid(0)); for (let i = 1; i <= n; i++) { const q = P[i % n], m = mid(i); ctx.quadraticCurveTo(q[0], q[1], m[0], m[1]); } ctx.closePath();
}
function partial(ctx, pts, f) {
  const P = pts.map(q => prj(...q)); let L = 0; const seg = [];
  for (let i = 1; i < P.length; i++) { const l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); seg.push(l); L += l; }
  let rem = L * f; ctx.beginPath(); ctx.moveTo(...P[0]);
  for (let i = 1; i < P.length && rem > 0; i++) { const k = Math.min(1, rem / seg[i - 1]); ctx.lineTo(lerp(P[i - 1][0], P[i][0], k), lerp(P[i - 1][1], P[i][1], k)); rem -= seg[i - 1]; }
  ctx.stroke();
}
function mapLabel(ctx, text, lon, lat, a, size = 30, italic = false, color = '#4a2410') {
  const [x, y] = prj(lon, lat); ctx.save(); ctx.globalAlpha = clamp(a); ctx.textAlign = 'center';
  ctx.font = italic ? `italic 600 ${size}px Cormorant` : `700 ${size}px Cinzel`; ctx.letterSpacing = italic ? '2px' : `${size * .25}px`;
  ctx.fillStyle = color; ctx.fillText(text, x, y); ctx.restore();
}
function drawMap(ctx, t, opts) {
  ctx.fillStyle = '#7a5a36'; ctx.fillRect(-W, -H, 3 * W, 3 * H);
  ctx.drawImage(parchment(), -W * .5, -H * .5, W * 2, H * 2);
  ctx.save(); ctx.shadowColor = 'rgba(60,25,5,.55)'; ctx.shadowBlur = 22;
  LANDS.forEach(l => { poly(ctx, l); ctx.fillStyle = '#e6cfa2'; ctx.fill(); }); ctx.restore();
  // inner coastal tint for depth
  LANDS.forEach(l => { ctx.save(); poly(ctx, l); ctx.clip(); ctx.strokeStyle = 'rgba(150,95,45,.35)'; ctx.lineWidth = 16; poly(ctx, l); ctx.stroke(); ctx.restore(); });
  ctx.strokeStyle = '#6a3a18'; ctx.lineWidth = 2.2; LANDS.forEach(l => { poly(ctx, l); ctx.stroke(); });
  // Sahara stipple
  const r = rng(12); ctx.fillStyle = 'rgba(150,90,40,.22)';
  for (let i = 0; i < 1400; i++) { const lon = -13 + r() * 46, lat = 17 + r() * 13; const [x, y] = prj(lon, lat); ctx.fillRect(x, y, 2, 2); }
  opts && opts(ctx, t);
}

// 6. Map: Mali stretches across West Africa
SCENES.map = (ctx, t, d) => {
  ctx.save(); const [mx, my] = prj(-6, 14.5);
  const ez = window.NOZOOM ? 0 : easeInOut(ramp(t, 0, d)); cam(ctx, 1.0 + .5 * ez, mx, my, (W / 2 - mx) * ez, (H / 2 - my) * ez);
  drawMap(ctx, t, (ctx, t) => {
    const fill = easeInOut(ramp(t, 1.0, 4.2));
    const [x0] = prj(-17, 0), [x1] = prj(3, 0), wx = lerp(x0 - 200, x1 + 200, fill);
    ctx.save(); poly(ctx, MALI); ctx.clip();
    const g = ctx.createLinearGradient(wx - 200, 0, wx, 0); g.addColorStop(0, 'rgba(205,140,45,.78)'); g.addColorStop(1, 'rgba(205,140,45,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
    ctx.save(); poly(ctx, MALI); ctx.clip(); ctx.fillStyle = 'rgba(205,140,45,.78)'; ctx.fillRect(0, 0, Math.max(0, wx - 200), H); ctx.restore();
    ctx.save(); ctx.globalAlpha = fill; ctx.strokeStyle = '#7a3208'; ctx.lineWidth = 3.5; ctx.setLineDash([12, 7]); poly(ctx, MALI); ctx.stroke(); ctx.restore();
    ctx.save(); ctx.strokeStyle = '#2c5876'; ctx.lineWidth = 4.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; partial(ctx, NIGER, easeInOut(ramp(t, 3.2, 7))); ctx.restore();
    mapLabel(ctx, 'MALI EMPIRE', -7.5, 14.4, ramp(t, 2.4, 3.4), 30, false, '#3d1706');
    mapLabel(ctx, 'Niger', -5.2, 13.2, ramp(t, 6, 7), 22, true, '#2c5876');
    mapLabel(ctx, 'Atlantic Ocean', -14, 21, ramp(t, 4.2, 5.2), 26, true, '#4a2410');
    mapLabel(ctx, 'S A H A R A', 6, 24, ramp(t, 5.2, 6.4), 30, false, 'rgba(90,45,15,.75)');
    [['Niani', -8.4, 11.4, -1], ['Timbuktu', -3, 16.8, -1], ['Gao', 0, 16.3, 1]].forEach(([n, lo, la, side], i) => {
      const a = ramp(t, 4.6 + i * .5, 5.4 + i * .5); const [x, y] = prj(lo, la);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#3d1706'; ctx.beginPath(); ctx.arc(x, y, 4.5, 0, 7); ctx.fill();
      ctx.font = '600 italic 21px Cormorant'; ctx.textAlign = side < 0 ? 'right' : 'left'; ctx.fillText(n, x + side * -1 * -10, y - 9); ctx.restore();
    });
  });
  ctx.restore();
  post(ctx, FRAME, {grain: .09, vignette: .6, fade: smooth(ramp(t, d - 1, d))});
};

// =====================================================================
// Scenes 7–28 + short-only
const NARROW = () => (typeof MODE !== 'undefined' && MODE === 'short');

// 7. Gold in the rivers: dawn panning for gold
SCENES.goldfield = (ctx, t, d) => {
  const p = t / d, flare = smooth(ramp(t, d - 2.6, d - 1.6));
  vgrad(ctx, [[0, '#1b1530'], [.4, '#6b3a3a'], [.62, '#e08a4a'], [.7, '#f3b26a'], [1, '#1a0d06']]);
  ctx.save(); cam(ctx, 1.02 + .1 * easeInOut(p), W / 2, 700);
  sun(ctx, 520, 640, 38); rays(ctx, 520, 640, t, .06);
  dunes(ctx, 690, 40, 5, 0, '#3e1f14');
  // river with shimmering reflections
  const ry = 720; const rg = ctx.createLinearGradient(0, ry, 0, ry + 160); rg.addColorStop(0, '#d98a4a'); rg.addColorStop(1, '#3a1c10');
  ctx.fillStyle = rg; ctx.fillRect(0, ry, W, 160);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const r = rng(3);
  for (let i = 0; i < 140; i++) { const x = (r() * W + t * 20 * (r() + .2)) % W, y = ry + 8 + r() * 140, w = 20 + r() * 80; ctx.fillStyle = `rgba(255,210,140,${.12 + .2 * Math.sin(t * 3 + i)})`; ctx.fillRect(x, y, w * (1 - (y - ry) / 200), 2); }
  ctx.restore();
  // miners standing knee-deep, working with calabash pans
  [[330, 3.0, 1], [760, 3.4, -1], [1220, 3.1, 1], [1600, 3.5, -1]].forEach(([x, s, f], i) => {
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, 800); ctx.clip();
    const y = 860 + Math.sin(t * 1.4 + i) * 3; ctx.save(); ctx.translate(x, y); ctx.rotate(.18 * f); figure(ctx, 0, 0, s, '#140804', i % 2 ? 1 : 0, f); ctx.restore();
    ctx.fillStyle = '#140804'; ctx.beginPath(); ctx.ellipse(x + f * 46 * s / 3, 772 + Math.sin(t * 2.2 + i) * 4, 30 * s / 3, 9 * s / 3, Math.sin(t * 2.2 + i) * .15, 0, 7); ctx.fill();
    ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(255,200,140,.35)'; ctx.lineWidth = 2;
    for (let k = 0; k < 3; k++) { const rr = ((t * .6 + k / 3 + i * .2) % 1); ctx.globalAlpha = 1 - rr; ctx.beginPath(); ctx.ellipse(x, 800, 30 + rr * 90, 5 + rr * 12, 0, 0, 7); ctx.stroke(); }
    ctx.restore();
  });
  dunes(ctx, 900, 20, 9, 0, '#140804');
  ctx.restore();
  // foreground calabash with swirling gold flecks
  const cx = W / 2, cy = 1010; ctx.save();
  const bg = ctx.createRadialGradient(cx, cy - 40, 20, cx, cy, 520); bg.addColorStop(0, '#5a2e14'); bg.addColorStop(1, '#1a0a04');
  ctx.fillStyle = bg; ctx.beginPath(); ctx.ellipse(cx, cy, 520, 190, 0, 0, 7); ctx.fill();
  ctx.fillStyle = 'rgba(120,70,30,.6)'; ctx.beginPath(); ctx.ellipse(cx, cy - 10, 470, 150, 0, 0, 7); ctx.fill();
  ctx.globalCompositeOperation = 'lighter'; const r2 = rng(19);
  for (let i = 0; i < 220; i++) {
    const rr = r2() * .95, a0 = r2() * 6.28, sp = (.4 + r2()) * (1 - rr * .6);
    const a = a0 + t * sp * .8, x = cx + Math.cos(a) * 450 * rr, y = cy - 10 + Math.sin(a) * 135 * rr;
    const tw = .4 + .6 * Math.abs(Math.sin(t * 4 + i)); const k = .5 + 1.5 * flare;
    ctx.fillStyle = `rgba(255,${200 + r2() * 55 | 0},120,${Math.min(1, .45 * tw * k)})`; ctx.beginPath(); ctx.arc(x, y, (1.5 + r2() * 2.5) * (1 + flare * .6), 0, 7); ctx.fill();
  }
  glow(ctx, cx, cy - 20, 500, `rgba(255,200,110,${.15 + .4 * flare})`);
  ctx.restore();
  post(ctx, FRAME);
};

// 8. Trade routes north across the Sahara
const ROUTES = [
  [[-3, 16.8], [-4.9, 23.6], [-4.3, 31.3], [-5, 34], [-5.6, 36]],
  [[0, 16.3], [1.6, 19.8], [9.5, 30.1], [10.2, 36.8], [13, 38.5]],
  [[0, 16.3], [7.8, 17.6], [14.4, 25.9], [21.3, 29.1], [31.2, 30.05]],
];
const CITIES = [['Timbuktu', -3, 16.8], ['Gao', 0, 16.3], ['Sijilmasa', -4.3, 31.3], ['Fez', -5, 34], ['Tunis', 10.2, 36.8], ['Cairo', 31.2, 30.05]];
function routeDraw(ctx, t, t0, gold = true) {
  ROUTES.forEach((rt, i) => {
    const f = easeInOut(ramp(t, t0 + i * .7, t0 + 4 + i * .7));
    ctx.save(); ctx.strokeStyle = gold ? '#B5651D' : '#6a3a18'; ctx.lineWidth = 4; ctx.setLineDash([16, 10]); ctx.lineDashOffset = -t * 30; partial(ctx, rt, f); ctx.restore();
    // moving caravan dots
    if (f > .2) for (let k = 0; k < 4; k++) {
      const u = ((t * .05 + k / 4 + i * .13) % 1) * f; const P = rt.map(q => prj(...q));
      let L = 0; const seg = []; for (let j = 1; j < P.length; j++) { const l = Math.hypot(P[j][0] - P[j - 1][0], P[j][1] - P[j - 1][1]); seg.push(l); L += l; }
      let rem = L * u, j = 1; while (j < P.length - 1 && rem > seg[j - 1]) { rem -= seg[j - 1]; j++; }
      const q = rem / seg[j - 1]; const x = lerp(P[j - 1][0], P[j][0], q), y = lerp(P[j - 1][1], P[j][1], q);
      glow(ctx, x, y, 30, 'rgba(255,190,80,.8)'); ctx.fillStyle = '#FFE3A0'; ctx.beginPath(); ctx.arc(x, y, 5, 0, 7); ctx.fill();
    }
  });
}
SCENES.goldmap = (ctx, t, d) => {
  ctx.save(); cam(ctx, 1.05 + .08 * (t / d), W / 2, H / 2);
  drawMap(ctx, t, (ctx, t) => {
    ctx.save(); poly(ctx, MALI); ctx.fillStyle = 'rgba(205,140,45,.6)'; ctx.fill(); ctx.restore();
    routeDraw(ctx, t, .6);
    CITIES.forEach(([n, lo, la], i) => { const a = ramp(t, 1 + i * .6, 1.8 + i * .6), [x, y] = prj(lo, la);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#3d1706'; ctx.beginPath(); ctx.arc(x, y, 6, 0, 7); ctx.fill(); ctx.font = '600 italic 26px Cormorant'; ctx.fillText(n, x + 12, y - 10); ctx.restore(); });
    mapLabel(ctx, 'MALI', -7.5, 14.2, 1, 30, false, '#3d1706');
    mapLabel(ctx, 'S A H A R A', 8, 23, 1, 30, false, 'rgba(90,45,15,.7)');
    mapLabel(ctx, 'Mediterranean Sea', 18, 35, ramp(t, 4, 5), 28, true, '#4a2410');
  });
  ctx.restore();
  post(ctx, FRAME, {grain: .09, vignette: .6});
};

// 9. Mali's horsemen guard the routes
SCENES.riders = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#0e0c1c'], [.45, '#3a2030'], [.7, '#b05a30'], [1, '#160a06']]);
  ctx.save(); cam(ctx, 1.03 + .06 * p, W / 2, H * .6, -40 * p);
  sun(ctx, 1450, 690, 30); glow(ctx, 1450, 690, 800, 'rgba(255,120,60,.25)');
  dunes(ctx, 760, 50, 4, t * 3, '#2b1510');
  // caravan far below
  for (let i = 0; i < 14; i++) camel(ctx, 200 + i * 95 + t * 22, 800, .35, t * 3 + i, '#1f0f09', i % 2 === 0);
  haze(ctx, 790, 40, 'rgba(230,140,80,1)', .25);
  // ridge with riders
  dunes(ctx, 900, 90, 77, 0, '#0b0504');
  const r = rng(6);
  for (let i = 0; i < 6; i++) { const x = 300 + i * 230 + r() * 40, y = 860 - Math.sin(i * .9) * 40 + r() * 10; horse(ctx, x, y + 40, 1.5 + r() * .2, t * .8 + i, '#0b0504'); }
  ctx.restore();
  dust(ctx, t, 61, 60, {alpha: .3, speed: 10});
  post(ctx, FRAME);
};

// 10. Close on the king
SCENES.eyes = (ctx, t, d) => {
  const p = t / d;
  ctx.fillStyle = '#070302'; ctx.fillRect(0, 0, W, H);
  ctx.save(); cam(ctx, 1, W / 2, H / 2);
  ctx.translate(W / 2, H / 2 + 80); const z = 2.3 + .5 * easeInOut(p); ctx.scale(z, z); ctx.translate(-W / 2, -(H / 2 + 80));
  king(ctx, W / 2, 1050, .9, .55, t);
  ctx.restore();
  dust(ctx, t, 91, 70, {alpha: .4, speed: 5});
  post(ctx, FRAME, {vignette: .95});
};

// 11. The Hajj sets out: caravan on a moonlit crest
SCENES.hajj = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#05060f'], [.5, '#1a1630'], [.75, '#5a3040'], [1, '#120806']]);
  const r = rng(2); ctx.fillStyle = '#fff';
  for (let i = 0; i < 260; i++) { const x = r() * W, y = r() * 600, a = .2 + .6 * Math.abs(Math.sin(t * .8 + i)); ctx.globalAlpha = a * r(); ctx.fillRect(x, y, 2, 2); } ctx.globalAlpha = 1;
  ctx.save(); cam(ctx, 1.0 + .07 * p, W / 2, H * .6);
  glow(ctx, 1300, 520, 500, 'rgba(255,230,200,.25)');
  ctx.fillStyle = '#F4E6CC'; ctx.shadowColor = '#fff2d8'; ctx.shadowBlur = 80; ctx.beginPath(); ctx.arc(1300, 520, 150, 0, 7); ctx.fill(); ctx.shadowBlur = 0;
  dunes(ctx, 820, 60, 14, t * 2, '#22141a');
  dunes(ctx, 900, 40, 15, t * 5, '#0c0608');
  for (let i = 0; i < 16; i++) { const x = -300 + i * 150 + t * 40; if (x > W + 100) continue;
    const y = 900 - 40 * (Math.sin((x + t * 5) * .00255 + 1.5) * .3); camel(ctx, x, 878, .8, t * 3 + i * 1.1, '#070304', i % 3 !== 2, i % 2 ? '#3a1a10' : null);
    if (i % 4 === 0) { ctx.fillStyle = '#070304'; ctx.fillRect(x - 6, 750, 3, 80); ctx.beginPath(); ctx.moveTo(x - 3, 752); ctx.quadraticCurveTo(x + 30, 760 + Math.sin(t * 3 + i) * 6, x + 46, 770); ctx.lineTo(x - 3, 782); ctx.fill(); } }
  ctx.restore();
  caption(ctx, '1324  ·  The pilgrimage to Mecca', t / d);
  post(ctx, FRAME);
};

// 12. Endless caravan receding to the horizon
SCENES.caravan = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#2a1410'], [.45, '#b4602e'], [.6, '#f0a35a'], [1, '#2a1408']]);
  sun(ctx, 960, 470, 34);
  ctx.save(); cam(ctx, 1.02 + .08 * p, W / 2, 520);
  haze(ctx, 480, 50, 'rgba(255,190,120,1)', .5);
  dunes(ctx, 500, 12, 2, 0, '#8a4824', .9);
  // S-curve of camels from horizon (small) to foreground (big)
  const N = 40;
  for (let i = N - 1; i >= 0; i--) {
    const u = i / (N - 1), z = Math.pow(u, 3.2); // 0 far .. 1 near
    const y = 500 + z * 470, s = .07 + z * 1.15;
    const x = 960 + Math.sin(u * 4.2 + .9) * (60 + z * 1100) + (t * 18 * s);
    const c = `rgb(${lerp(140, 18, z) | 0},${lerp(70, 8, z) | 0},${lerp(40, 4, z) | 0})`;
    camel(ctx, x, y, s, t * 3 + i * .9, c, i % 3 === 0, z > .3 && i % 2 ? '#5a2a10' : null);
    if (z > .25 && i % 2) glow(ctx, x - 4 * s, y - 70 * s, 40 * s, 'rgba(255,200,100,.5)');
  }
  ctx.restore();
  dust(ctx, t, 12, 100, {alpha: .4, speed: 16, dir: [1, -.1]});
  caption(ctx, 'Later chroniclers claimed…', ramp(t, 0, d * .55));
  const k = smooth(ramp(t, d * .6, d * .6 + .6)) * (1 - smooth(ramp(t, d - .8, d)));
  title(ctx, '~100 CAMEL-LOADS OF GOLD', W / 2, 160, NARROW() ? 44 : 64, k, {spacing: .08});
  post(ctx, FRAME);
};

// 13. Watchers on the dunes
SCENES.watchers = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#130b14'], [.5, '#6a3426'], [.72, '#d78246'], [1, '#120806']]);
  ctx.save(); cam(ctx, 1.05 - .04 * p, W / 2, H * .7, 30 * p);
  sun(ctx, 1100, 640, 26);
  dunes(ctx, 700, 30, 31, 0, '#4a2416');
  // glowing caravan in the valley
  for (let i = 0; i < 40; i++) { const x = 300 + i * 38 + t * 8, y = 735 + Math.sin(i * .5) * 6; camel(ctx, x, y, .16, t * 3 + i, '#2a120a', false); if (i % 3 === 0) glow(ctx, x, y - 14, 30, 'rgba(255,190,90,.6)'); }
  haze(ctx, 730, 30, 'rgba(255,170,100,1)', .35);
  dunes(ctx, 1000, 120, 8, 0, '#0b0504');
  [[420, 960, 3.6, 0], [600, 985, 4.0, 2], [790, 950, 3.3, 1]].forEach(([x, y, s, v], i) => figure(ctx, x, y, s, '#0b0504', v, 1, Math.sin(t + i) * .3));
  ctx.restore();
  post(ctx, FRAME);
};

// 14. "Then he reached Cairo." — the gates, closer, stillness
SCENES.gates2 = (ctx, t, d) => {
  vgrad(ctx, [[0, '#120a12'], [.38, '#5a2a1a'], [.62, '#c8692c'], [.72, '#f0a050'], [1, '#2a1408']]);
  ctx.save(); cam(ctx, 1.55 + .05 * (t / d), 1360, 640);
  sun(ctx, 1240, 700, 46); rays(ctx, 1240, 700, t, .08);
  cairo(ctx, 1200, 760, .55, 'rgba(60,24,12,.75)', 7);
  dunes(ctx, 800, 30, 11, 0, '#4a2312');
  gate(ctx, 1360, 820, .62, '#2a110a');
  for (let i = 0; i < 4; i++) camel(ctx, 1150 + i * 40 + Math.min(t, 1.2) * 20, 860, .5, 2 + i, '#1d0c06', true);
  dunes(ctx, 860, 24, 21, 0, '#2b1309');
  ctx.restore();
  post(ctx, FRAME, {fade: smooth(ramp(t, d - .5, d))});
};

// 15. The historian: al-Umari writing by candlelight
SCENES.scribe = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#120806'], [.6, '#2a140a'], [1, '#0a0503']]);
  ctx.save(); cam(ctx, 1.05 + .08 * p, W * .55, H * .6);
  glow(ctx, 520, 520, 520, 'rgba(200,110,50,.35)');
  for (let a = 0; a < 3; a++) { ctx.fillStyle = 'rgba(30,14,8,.8)'; ctx.beginPath(); ctx.moveTo(120 + a * 140, 0); ctx.lineTo(120 + a * 140, 360); ctx.arc(170 + a * 140, 360, 50, Math.PI, 0, true); ctx.lineTo(220 + a * 140, 0); ctx.fill(); }
  candle(ctx, 1240, 640, 1.4, t);
  // desk + parchment
  ctx.fillStyle = '#140905'; ctx.fillRect(500, 700, 1100, 40); ctx.fillRect(560, 740, 30, 300); ctx.fillRect(1520, 740, 30, 300);
  ctx.save(); ctx.translate(980, 690); ctx.transform(1, 0, -.35, .5, 0, 0);
  const pg = ctx.createLinearGradient(-260, -300, 260, 0); pg.addColorStop(0, '#d9b98a'); pg.addColorStop(1, '#8a6238'); ctx.fillStyle = pg; ctx.fillRect(-260, -300, 520, 300);
  // calligraphy strokes appear right-to-left
  const r = rng(5); ctx.strokeStyle = '#2a1408'; ctx.lineWidth = 3.2; ctx.lineCap = 'round';
  const lines = 9, f = ramp(t, .5, d - .6) * lines;
  for (let l = 0; l < lines; l++) { const y = -270 + l * 30, done = clamp(f - l); if (done <= 0) break;
    let x = 230; ctx.beginPath(); ctx.moveTo(x, y);
    while (x > 230 - 460 * done) { const w = 14 + r() * 24; ctx.quadraticCurveTo(x - w / 2, y - 6 - r() * 14, x - w, y + (r() - .5) * 4); if (r() < .3) { ctx.moveTo(x - w - 6, y - 12); ctx.lineTo(x - w - 5, y + 2); } x -= w; }
    ctx.stroke(); }
  ctx.restore();
  // scribe silhouette (left), arm toward page
  ctx.fillStyle = '#060302';
  ctx.beginPath(); ctx.moveTo(300, 1080); ctx.quadraticCurveTo(290, 760, 420, 640); ctx.quadraticCurveTo(480, 600, 560, 620); ctx.quadraticCurveTo(640, 660, 640, 760); ctx.lineTo(700, 1080); ctx.fill();
  ctx.beginPath(); ctx.ellipse(500, 540, 62, 70, .2, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(490, 488, 84, 46, .15, Math.PI, 0); ctx.fill();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(255,170,90,.55)'; ctx.lineWidth = 4; ctx.shadowColor = '#ff9a40'; ctx.shadowBlur = 14;
  ctx.beginPath(); ctx.ellipse(500, 540, 62, 70, .2, -1.2, 1.0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(560, 620); ctx.quadraticCurveTo(640, 660, 640, 760); ctx.stroke(); ctx.restore();
  const hx = 820 + Math.sin(t * 2) * 20 + ramp(t, 0, d) * -40;
  ctx.lineWidth = 46; ctx.strokeStyle = '#060302'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(580, 680); ctx.quadraticCurveTo(700, 700, hx, 655); ctx.stroke();
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(hx + 10, 640); ctx.lineTo(hx + 60, 560); ctx.stroke();
  ctx.restore();
  dust(ctx, t, 15, 60, {alpha: .35, speed: 4});
  caption(ctx, 'Ibn Fadlallah al-Umari  ·  14th century', p);
  post(ctx, FRAME, {vignette: .9});
};

// 16. Giving gold away in Cairo
SCENES.giving = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#2a1410'], [.5, '#a5532a'], [.78, '#e3a05a'], [1, '#2a1208']]);
  ctx.save(); cam(ctx, 1.06 + .06 * p, W / 2, H * .62);
  glow(ctx, W / 2, 560, 700, 'rgba(255,190,110,.45)');
  cairo(ctx, 960, 760, 1.1, 'rgba(60,24,12,.8)', 21);
  // central giver (taller, crown-like turban) and crowd around
  const cx = W / 2, cy = 960;
  figure(ctx, cx, cy, 3.2, '#0d0503', 0, 1, 0);
  glow(ctx, cx, cy - 300, 160, 'rgba(255,200,110,.35)');
  const r = rng(8); const people = [];
  for (let i = 0; i < 12; i++) { const side = i % 2 ? 1 : -1, k = (i >> 1) + 1; const x = cx + side * (120 + k * 115 + r() * 30), y = cy + 10 + r() * 30; people.push([x, y]); figure(ctx, x, y, 2.2 + r() * .4, '#120604', i % 5, -side, 0); }
  // arcs of gold flying from giver to people
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 26; i++) { const q = people[i % people.length]; const u = ((t * .7 + i * .37) % 1);
    const sx = cx + (q[0] > cx ? 30 : -30), sy = cy - 190; const ex = q[0], ey = q[1] - 150;
    const x = lerp(sx, ex, u), y = lerp(sy, ey, u) - Math.sin(u * Math.PI) * 140;
    glow(ctx, x, y, 22, 'rgba(255,200,90,.7)'); ctx.fillStyle = '#FFE7A8'; ctx.beginPath(); ctx.arc(x, y, 4.5, 0, 7); ctx.fill(); }
  ctx.restore();
  ctx.restore();
  dust(ctx, t, 16, 80, {alpha: .45, speed: 9});
  post(ctx, FRAME);
};

// 17. The market: too much gold, value falls (illustrative)
SCENES.chart = (ctx, t, d) => {
  ctx.drawImage(parchment(), 0, 0);
  const nar = NARROW(); const x0 = nar ? 700 : 360, x1 = nar ? 1240 : 1560, y0 = 260, y1 = 820;
  ctx.strokeStyle = '#4a2410'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0, y1); ctx.lineTo(x1, y1); ctx.stroke();
  ctx.font = '700 30px Cinzel'; ctx.fillStyle = '#4a2410'; ctx.letterSpacing = '6px'; ctx.textAlign = 'left';
  ctx.fillText('VALUE OF GOLD IN CAIRO', x0, y0 - 40);
  ctx.font = 'italic 600 26px Cormorant'; ctx.letterSpacing = '1px'; ctx.fillText('illustrative', x0, y1 + 50);
  ctx.textAlign = 'center'; ctx.fillText('before 1324', x0 + (x1 - x0) * .18, y1 + 40); ctx.fillText('1324', x0 + (x1 - x0) * .4, y1 + 40);
  const f = easeInOut(ramp(t, .6, d - 1));
  const pts = []; for (let i = 0; i <= 100; i++) { const u = i / 100; let v = u < .38 ? .2 + Math.sin(u * 30) * .012 : .2 + .62 * easeOut((u - .38) / .25) - .05 * Math.max(0, u - .7); pts.push([x0 + u * (x1 - x0), y0 + v * (y1 - y0)]); }
  ctx.strokeStyle = '#8A2A10'; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.beginPath();
  pts.slice(0, Math.max(2, Math.round(f * 100))).forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke();
  const last = pts[Math.max(1, Math.round(f * 100)) - 1]; glow(ctx, last[0], last[1], 60, 'rgba(160,40,10,.5)');
  // falling coin icons
  for (let i = 0; i < 5; i++) { const u = ramp(t, 1.5 + i * .5, 3 + i * .5); if (!u) continue; const x = x0 + (x1 - x0) * (.45 + i * .1), y = y0 + 60 + easeOut(u) * 400;
    ctx.fillStyle = `rgba(200,140,50,${.8 * (1 - u * .5)})`; ctx.beginPath(); ctx.ellipse(x, y, 22, 22 * Math.abs(Math.cos(u * 8)), 0, 0, 7); ctx.fill(); }
  post(ctx, FRAME, {grain: .09, vignette: .6});
};

// 18. Twelve years
SCENES.years = (ctx, t, d) => {
  ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H); glow(ctx, W / 2, H / 2, 800, 'rgba(160,80,30,.35)');
  const nar = NARROW();
  const yr = 1324 + Math.floor(12 * easeInOut(ramp(t, .6, d * .55)));
  title(ctx, String(yr), W / 2, H / 2 - 70, nar ? 150 : 210, ramp(t, 0, .6), {spacing: .06});
  const k = ramp(t, d * .58, d * .58 + .7);
  title(ctx, '12 YEARS LATER', W / 2, H / 2 + 110, nar ? 46 : 64, k, {color: '#E9CFA4', spacing: .22});
  title(ctx, 'still not recovered', W / 2, H / 2 + 190, nar ? 40 : 46, ramp(t, d * .66, d * .66 + .7), {font: 'Cormorant', weight: 600, italic: true, color: '#d9b98a', spacing: .02});
  dust(ctx, t, 18, 70, {alpha: .35, speed: 5});
  post(ctx, FRAME, {vignette: .9});
};

// 19. Wide Cairo with the Nile and pyramids
SCENES.cairowide = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#1d0f18'], [.4, '#7a3a2a'], [.6, '#e08848'], [.66, '#f5b46a'], [1, '#1a0c06']]);
  ctx.save(); cam(ctx, 1.08, W / 2, H / 2, 60 - 120 * easeInOut(p));
  sun(ctx, 600, 600, 40); rays(ctx, 600, 600, t, .05);
  ctx.fillStyle = 'rgba(80,35,18,.7)'; [[260, 640, 150], [470, 640, 120], [620, 640, 70]].forEach(([x, y, s]) => { ctx.beginPath(); ctx.moveTo(x - s, y); ctx.lineTo(x, y - s * .95); ctx.lineTo(x + s, y); ctx.fill(); });
  haze(ctx, 630, 40, 'rgba(255,170,100,1)', .4);
  cairo(ctx, 1300, 700, .8, 'rgba(50,20,10,.9)', 33);
  // Nile
  const ny = 720; const ng = ctx.createLinearGradient(0, ny, 0, H); ng.addColorStop(0, '#e59a55'); ng.addColorStop(1, '#2a140a'); ctx.fillStyle = ng; ctx.fillRect(-200, ny, W + 400, H - ny);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const r = rng(31);
  for (let i = 0; i < 120; i++) { const x = (r() * W + t * 12) % W, y = ny + 6 + r() * 300; ctx.fillStyle = `rgba(255,200,140,${.08 + .15 * Math.sin(t * 2 + i)})`; ctx.fillRect(x, y, 30 + r() * 70, 2); } ctx.restore();
  [[700, 800, 1.0], [1150, 860, 1.4], [1600, 780, .8]].forEach(([x, y, s], i) => boat(ctx, x + t * 10 * s, y, s, '#120604', t * 1.4 + i));
  ctx.restore();
  post(ctx, FRAME);
};

// 20. Riding home, a look back
SCENES.ride = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#0f0a16'], [.5, '#4a2430'], [.72, '#b8603a'], [1, '#120806']]);
  ctx.save(); cam(ctx, 1.04 + .05 * p, W / 2, H * .6);
  sun(ctx, 1500, 700, 30);
  cairo(ctx, 1500, 760, .4, 'rgba(50,20,12,.8)', 7);
  dunes(ctx, 780, 40, 41, 0, '#2c150e');
  ctx.save(); ctx.translate(900 - t * 30, 900); ctx.scale(-1, 1); camel(ctx, 0, 0, 2.2, t * 2.6, '#0a0403', true, '#4a1e0a'); ctx.restore();
  for (let i = 0; i < 5; i++) { ctx.save(); ctx.translate(1250 + i * 120 - t * 30, 860); ctx.scale(-1, 1); camel(ctx, 0, 0, .9, t * 2.6 + i, '#160905', i % 2 === 0); ctx.restore(); }
  dunes(ctx, 960, 40, 42, 0, '#0a0403');
  ctx.restore();
  dust(ctx, t, 20, 60, {alpha: .3, speed: 12, dir: [-1, -.1]});
  post(ctx, FRAME);
};

// 21. Borrowing money: empty chest, merchant's ledger
SCENES.borrow = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#140906'], [.6, '#24120a'], [1, '#080403']]);
  ctx.save(); cam(ctx, 1.04 + .08 * p, W / 2, H * .55);
  glow(ctx, 1660, 560, 520, 'rgba(210,120,55,.4)');
  candle(ctx, 1180, 560, 1.2, t, 3);
  // table
  ctx.fillStyle = '#170a05'; ctx.fillRect(700, 600, 900, 30);
  // ledger
  ctx.save(); ctx.translate(1000, 590); ctx.transform(1, 0, -.3, .45, 0, 0); ctx.fillStyle = '#c9a676'; ctx.fillRect(-160, -200, 320, 200);
  ctx.strokeStyle = 'rgba(40,20,8,.7)'; ctx.lineWidth = 2; for (let i = 0; i < 8; i++) { ctx.beginPath(); ctx.moveTo(-140, -180 + i * 22); ctx.lineTo(120, -180 + i * 22); ctx.stroke(); } ctx.restore();
  // coin stacks being counted
  for (let s = 0; s < 4; s++) { const n = 3 + s * 2 - (s === 3 ? Math.floor(ramp(t, 2, d) * 4) : 0); for (let k = 0; k < n; k++) { ctx.fillStyle = k % 2 ? '#c88a3a' : '#e2a95a'; ctx.beginPath(); ctx.ellipse(1300 + s * 50, 595 - k * 7, 20, 6, 0, 0, 7); ctx.fill(); } }
  // merchant silhouette (right)
  ctx.fillStyle = '#050201';
  ctx.beginPath(); ctx.moveTo(1500, 1080); ctx.quadraticCurveTo(1480, 700, 1560, 620); ctx.quadraticCurveTo(1640, 580, 1720, 640); ctx.quadraticCurveTo(1780, 720, 1800, 1080); ctx.fill();
  ctx.beginPath(); ctx.ellipse(1650, 540, 55, 62, -.2, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(1655, 495, 74, 40, -.1, Math.PI, 0); ctx.fill();
  ctx.lineWidth = 40; ctx.strokeStyle = '#050201'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(1560, 680); ctx.quadraticCurveTo(1460, 640, 1380 + Math.sin(t * 3) * 10, 590); ctx.stroke();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(255,170,90,.5)'; ctx.lineWidth = 4; ctx.shadowColor = '#ff9a40'; ctx.shadowBlur = 14; ctx.beginPath(); ctx.ellipse(1650, 540, 55, 62, -.2, 2.2, 4.4); ctx.stroke(); ctx.beginPath(); ctx.moveTo(1560, 620); ctx.quadraticCurveTo(1480, 700, 1500, 1080); ctx.stroke(); ctx.restore();
  ctx.restore();
  // empty chest in the foreground (left)
  ctx.save(); ctx.translate(380, 960);
  glow(ctx, 0, -120, 380, 'rgba(180,100,40,.25)');
  const cg = ctx.createLinearGradient(0, -170, 0, 20); cg.addColorStop(0, '#4a2610'); cg.addColorStop(1, '#1a0c06');
  ctx.fillStyle = cg; ctx.fillRect(-220, -170, 440, 190);
  ctx.fillStyle = '#040201'; ctx.beginPath(); ctx.ellipse(0, -170, 205, 34, 0, 0, 7); ctx.fill();
  ctx.save(); ctx.translate(0, -175); ctx.transform(1, 0, 0, -.55, 0, 0); ctx.fillStyle = '#3a1c0c'; ctx.fillRect(-220, 0, 440, 230); ctx.strokeStyle = '#b07a3a'; ctx.lineWidth = 8; ctx.strokeRect(-220, 0, 440, 230); ctx.restore();
  ctx.strokeStyle = '#b07a3a'; ctx.lineWidth = 8; ctx.strokeRect(-220, -170, 440, 190); ctx.fillStyle = '#b07a3a'; ctx.fillRect(-20, -120, 40, 50);
  ctx.restore();
  dust(ctx, t, 21, 50, {alpha: .3, speed: 4});
  post(ctx, FRAME, {vignette: .9});
};

// 22. Return home: cold to warm dawn
SCENES.returnhome = (ctx, t, d) => {
  const p = t / d, w = easeInOut(ramp(t, 0, d));
  const mix = (a, b) => `rgb(${a.map((v, i) => lerp(v, b[i], w) | 0).join(',')})`;
  vgrad(ctx, [[0, mix([10, 14, 30], [40, 20, 30])], [.5, mix([40, 50, 80], [190, 100, 60])], [.7, mix([90, 90, 110], [250, 180, 110])], [1, mix([10, 10, 16], [30, 16, 8])]]);
  ctx.save(); cam(ctx, 1.03 + .05 * p, W / 2, H * .62);
  sun(ctx, 1450, 760 - 110 * w, 34 * (.6 + .4 * w));
  dunes(ctx, 800, 40, 51, t * 3, mix([30, 30, 40], [70, 36, 20]));
  for (let i = 0; i < 12; i++) { const x = -200 + i * 170 + t * 40; camel(ctx, x, 880, .85, t * 3 + i, mix([12, 12, 18], [18, 8, 4]), i % 2 === 0, i % 3 === 1 ? '#5a2a10' : null);
    if (i % 3 === 0) figure(ctx, x - 70, 880, 1.2, mix([12, 12, 18], [18, 8, 4]), 4, 1); }
  dunes(ctx, 960, 30, 52, t * 8, mix([6, 6, 10], [12, 6, 3]));
  ctx.restore();
  post(ctx, FRAME);
};

// Djinguereber mosque silhouette (mud brick, toron beams)
function djinguereber(ctx, x, base, s, color, rise = 1) {
  ctx.save(); ctx.translate(x, base); ctx.scale(s, s);
  ctx.beginPath(); ctx.rect(-1400, -620 * rise, 2800, 640); ctx.clip();
  ctx.fillStyle = color;
  // long wall with buttresses
  ctx.fillRect(-700, -170, 1400, 170);
  for (let i = -7; i <= 7; i++) { ctx.beginPath(); ctx.moveTo(i * 95 - 18, 0); ctx.lineTo(i * 95 - 12, -205); ctx.quadraticCurveTo(i * 95, -222, i * 95 + 12, -205); ctx.lineTo(i * 95 + 18, 0); ctx.fill(); }
  // main tapered tower (minaret)
  ctx.beginPath(); ctx.moveTo(-150, 0); ctx.lineTo(-95, -470); ctx.quadraticCurveTo(-60, -520, -40, -540); ctx.lineTo(40, -540); ctx.quadraticCurveTo(60, -520, 95, -470); ctx.lineTo(150, 0); ctx.fill();
  ctx.fillRect(-30, -580, 60, 44); ctx.beginPath(); ctx.moveTo(-34, -580); ctx.lineTo(0, -620); ctx.lineTo(34, -580); ctx.fill();
  // second smaller tower
  ctx.beginPath(); ctx.moveTo(420, 0); ctx.lineTo(455, -300); ctx.lineTo(505, -300); ctx.lineTo(540, 0); ctx.fill();
  ctx.beginPath(); ctx.moveTo(458, -300); ctx.lineTo(480, -340); ctx.lineTo(502, -300); ctx.fill();
  // toron beams sticking out
  ctx.strokeStyle = color; ctx.lineWidth = 7; ctx.lineCap = 'butt';
  for (let row = 0; row < 7; row++) { const y = -70 - row * 62, half = 150 - (row * 62 + 70) * (55 / 470); for (let k = -3; k <= 3; k++) { const bx = k * half / 3.4; ctx.beginPath(); ctx.moveTo(bx - 8, y); ctx.lineTo(bx - 8 - (k < 0 ? 26 : k > 0 ? -26 : 0), y + 2); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-half - 2, y); ctx.lineTo(-half - 30, y); ctx.moveTo(half + 2, y); ctx.lineTo(half + 30, y); ctx.stroke(); }
  for (let i = -7; i <= 7; i++) { ctx.beginPath(); ctx.moveTo(i * 95 - 40, -110); ctx.lineTo(i * 95 + 40, -110); ctx.stroke(); }
  ctx.restore();
}
// 23. Djinguereber mosque rises
SCENES.mosque = (ctx, t, d) => {
  const p = t / d;
  vgrad(ctx, [[0, '#2a1a2a'], [.45, '#a8603a'], [.7, '#f2b06a'], [1, '#2a160a']]);
  ctx.save(); cam(ctx, 1.02 + .06 * p, W / 2, 760);
  sun(ctx, 1500, 560, 40); rays(ctx, 1500, 560, t, .07);
  dunes(ctx, 820, 20, 71, 0, '#7a4224', .8);
  djinguereber(ctx, 900, 900, 1.0, '#2a1208', easeOut(ramp(t, .2, d * .5)));
  // rim of warm light on the mud walls
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .25; djinguereber(ctx, 902, 898, 1.0, '#ff9a50', easeOut(ramp(t, .2, d * .5))); ctx.restore();
  djinguereber(ctx, 900, 904, 1.0, '#2a1208', easeOut(ramp(t, .2, d * .5)));
  for (let i = 0; i < 9; i++) figure(ctx, 220 + i * 190 + Math.sin(i) * 40, 1000, 1.8, '#0d0503', i % 5, i % 2 ? 1 : -1);
  dunes(ctx, 1010, 10, 72, 0, '#0d0503');
  ctx.restore();
  caption(ctx, 'Djinguereber Mosque, Timbuktu  ·  begun c. 1327', ramp(t, 0, d * .62));
  const k = smooth(ramp(t, d * .7, d * .7 + .5)) * (1 - smooth(ramp(t, d - .6, d)));
  title(ctx, 'STILL STANDING TODAY', W / 2, 150, NARROW() ? 40 : 56, k, {spacing: .18});
  post(ctx, FRAME);
};

// 24. Timbuktu manuscripts
SCENES.library = (ctx, t, d) => {
  const p = t / d;
  ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
  ctx.save(); cam(ctx, 1.05 + .1 * p, W / 2, H / 2, -60 * p);
  candle(ctx, 960, 760, 1.5, t, 7);
  const r = rng(24);
  for (let sh = 0; sh < 5; sh++) { const y = 180 + sh * 170; ctx.fillStyle = '#160a05'; ctx.fillRect(-100, y + 120, W + 200, 16);
    let x = -80; while (x < W + 100) { const w = 40 + r() * 70, h = 50 + r() * 60; const lit = Math.max(0, 1 - Math.hypot(x - 960, y - 600) / 1000);
      const c = [90 + r() * 60, 40 + r() * 30, 15 + r() * 15].map(v => v * (.35 + lit));
      ctx.fillStyle = `rgb(${c.map(v => v | 0).join(',')})`; const stack = 1 + (r() * 4 | 0);
      for (let k = 0; k < stack; k++) ctx.fillRect(x, y + 120 - (k + 1) * (h / stack + 2), w, h / stack);
      x += w + 6 + r() * 20; } }
  ctx.restore();
  // floating pages
  for (let i = 0; i < 6; i++) { const u = (t * .08 + i / 6) % 1, x = 300 + i * 260 + Math.sin(t + i) * 40, y = H - u * (H + 200);
    ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(t * .7 + i) * .5); ctx.globalAlpha = .5; ctx.fillStyle = '#d9b98a'; ctx.fillRect(-40, -28, 80, 56); ctx.restore(); }
  dust(ctx, t, 24, 80, {alpha: .4, speed: 5});
  caption(ctx, 'Timbuktu: tens of thousands of manuscripts', p);
  post(ctx, FRAME, {vignette: .85});
};

// 25. After the Catalan Atlas (1375): portolan lines + the king in ink and gold
SCENES.atlas = (ctx, t, d) => {
  const p = t / d;
  ctx.save(); cam(ctx, 1.0 + .25 * easeInOut(p), W * .55, H * .55);
  ctx.drawImage(parchment(), 0, 0);
  // rhumb lines from compass roses
  const roses = [[300, 300], [1500, 260], [900, 820]];
  ctx.save(); ctx.globalAlpha = .35 * ramp(t, 0, 1.5);
  roses.forEach(([x, y], k) => { for (let i = 0; i < 32; i++) { const a = i / 32 * 6.283; ctx.strokeStyle = i % 4 === 0 ? '#8a2a10' : (i % 2 ? '#2f5a3a' : '#4a2410'); ctx.lineWidth = i % 4 === 0 ? 2 : 1; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * 2500, y + Math.sin(a) * 2500); ctx.stroke(); } });
  ctx.restore();
  // compass rose
  ctx.save(); ctx.translate(300, 300); ctx.globalAlpha = ramp(t, .3, 1.5);
  for (let i = 0; i < 8; i++) { ctx.rotate(Math.PI / 4); ctx.fillStyle = i % 2 ? '#8a2a10' : '#2f4a6a'; ctx.beginPath(); ctx.moveTo(0, -70); ctx.lineTo(12, 0); ctx.lineTo(-12, 0); ctx.fill(); }
  ctx.restore();
  // the king drawn in ink + gold leaf (stylized homage), with a camel rider approaching
  const a = ramp(t, .8, 2.2); ctx.save(); ctx.globalAlpha = a; ctx.translate(1080, 600); ctx.scale(1.4, 1.4);
  ctx.strokeStyle = '#2a1408'; ctx.lineWidth = 2.5; ctx.lineJoin = 'round';
  // throne
  ctx.fillStyle = '#2f6a4a'; ctx.fillRect(-95, 60, 190, 14); ctx.strokeRect(-95, 60, 190, 14);
  ctx.fillStyle = '#C9953E'; ctx.fillRect(-90, -60, 14, 120); ctx.fillRect(76, -60, 14, 120); ctx.strokeRect(-90, -60, 14, 120); ctx.strokeRect(76, -60, 14, 120);
  // robe, seated, with folds
  ctx.fillStyle = '#7a3a28'; ctx.beginPath(); ctx.moveTo(-34, -40); ctx.quadraticCurveTo(-70, 10, -78, 60); ctx.lineTo(78, 60); ctx.quadraticCurveTo(70, 10, 34, -40); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(42,20,8,.6)'; [-40, -14, 14, 40].forEach(x => { ctx.beginPath(); ctx.moveTo(x * .5, -30); ctx.quadraticCurveTo(x * 1.1, 20, x * 1.3, 58); ctx.stroke(); });
  ctx.strokeStyle = '#2a1408'; ctx.fillStyle = '#D8C49A'; ctx.beginPath(); ctx.moveTo(-34, -40); ctx.lineTo(0, -18); ctx.lineTo(34, -40); ctx.stroke();
  // head with beard
  ctx.fillStyle = '#3a2418'; ctx.beginPath(); ctx.ellipse(0, -62, 20, 24, 0, 0, 7); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-14, -52); ctx.quadraticCurveTo(0, -24, 14, -52); ctx.fill();
  // crown gold leaf
  ctx.fillStyle = '#E2AE48'; ctx.beginPath(); ctx.moveTo(-22, -80); ctx.lineTo(-26, -108); ctx.lineTo(-12, -94); ctx.lineTo(0, -116); ctx.lineTo(12, -94); ctx.lineTo(26, -108); ctx.lineTo(22, -80); ctx.closePath(); ctx.fill(); ctx.stroke();
  // scepter + raised nugget
  ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(30, -24); ctx.lineTo(58, -40); ctx.stroke();
  ctx.strokeStyle = '#B8862E'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(60, 58); ctx.lineTo(60, -110); ctx.stroke(); ctx.fillStyle = '#E2AE48'; ctx.beginPath(); ctx.moveTo(60, -128); ctx.lineTo(68, -110); ctx.lineTo(52, -110); ctx.fill();
  ctx.strokeStyle = '#2a1408'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-30, -24); ctx.quadraticCurveTo(-60, -30, -78, -50); ctx.stroke();
  const pulse = .7 + .3 * Math.sin(t * 2.5); glow(ctx, -86, -58, 80, `rgba(255,200,80,${.65 * pulse * a})`);
  ctx.fillStyle = '#F2C04E'; ctx.beginPath(); ctx.ellipse(-86, -58, 13, 11, .3, 0, 7); ctx.fill(); ctx.stroke();
  // label in the atlas's own words
  ctx.font = 'italic 600 26px Cormorant'; ctx.fillStyle = '#5a2010'; ctx.textAlign = 'center'; ctx.fillText('Musse Melly', 0, 108);
  ctx.restore();
  // approaching rider on camel, in ink
  const ra = ramp(t, 1.6, 3); ctx.save(); ctx.globalAlpha = ra; camel(ctx, 640 + 40 * easeOut(ramp(t, 1.6, d)), 760, 1.1, 1.5, '#3a2014', true, '#7a3a28'); ctx.restore();
  ctx.restore();
  ctx.restore();
  caption(ctx, 'After the Catalan Atlas (1375), Bibliothèque nationale de France', p);
  post(ctx, FRAME, {grain: .09, vignette: .65});
};

// 26. Richest man in history?
SCENES.richest = (ctx, t, d) => {
  const p = t / d;
  ctx.fillStyle = '#050302'; ctx.fillRect(0, 0, W, H);
  ctx.save(); cam(ctx, 1 - .08 * p, W / 2, H * .6);
  king(ctx, W / 2, 1000, .62, .5, t);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const r = rng(26);
  for (let i = 0; i < 240; i++) { const rr = 200 + r() * 700, a = r() * 6.28 + t * (.05 + r() * .1) * (r() < .5 ? 1 : -1); const x = W / 2 + Math.cos(a) * rr, y = 640 + Math.sin(a) * rr * .45;
    ctx.fillStyle = `rgba(255,210,120,${.2 + .4 * Math.abs(Math.sin(t * 2 + i))})`; ctx.beginPath(); ctx.arc(x, y, 1.5 + r() * 2, 0, 7); ctx.fill(); }
  ctx.restore(); ctx.restore();
  const nar = NARROW();
  title(ctx, nar ? 'RICHEST MAN' : 'THE RICHEST MAN IN HISTORY', W / 2, 150, nar ? 54 : 70, smooth(ramp(t, .3, 1.2)) * (1 - .6 * smooth(ramp(t, d * .45, d * .5))), {spacing: .1});
  title(ctx, '?', W / 2, 300, 140, smooth(ramp(t, d * .42, d * .5)) * (1 - smooth(ramp(t, d - .6, d))), {spacing: 0});
  post(ctx, FRAME, {vignette: .95});
};

// 27. A fleet sails into the Atlantic and vanishes
SCENES.fleet = (ctx, t, d) => {
  const p = t / d, fog = easeInOut(ramp(t, d * .45, d - .5));
  vgrad(ctx, [[0, '#0c1018'], [.45, '#2a2a3a'], [.62, '#9a6a5a'], [1, '#070a10']]);
  glow(ctx, 960, 560, 600, 'rgba(255,170,120,.25)');
  ctx.save(); cam(ctx, 1.02 + .06 * p, W / 2, 560);
  // sea layers
  for (let L = 0; L < 6; L++) { const y = 580 + L * 85; ctx.fillStyle = `rgb(${10 + L * 3},${16 + L * 3},${26 + L * 4})`; ctx.beginPath(); ctx.moveTo(-50, H + 50);
    for (let x = -50; x <= W + 50; x += 20) ctx.lineTo(x, y + Math.sin(x * .006 + t * (.8 + L * .2) + L) * (6 + L * 4)); ctx.lineTo(W + 50, H + 50); ctx.fill();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,190,150,${.05 + .02 * L})`; ctx.lineWidth = 2; ctx.beginPath(); for (let x = -50; x <= W + 50; x += 20) ctx.lineTo(x, y + Math.sin(x * .006 + t * (.8 + L * .2) + L) * (6 + L * 4)); ctx.stroke(); ctx.restore();
    if (L === 0) for (let b = 0; b < 9; b++) { const bx = 200 + b * 190 + t * 22 * (1 - fog * .3), by = 590 + (b % 3) * 14; ctx.save(); ctx.globalAlpha = 1 - fog * .95; boat(ctx, bx, by + 10, .95 - (b % 3) * .15, '#05070c', t * 1.4 + b); ctx.restore(); }
  }
  ctx.restore();
  // fog rolling in
  ctx.save(); ctx.globalAlpha = .75 * fog; const fg = ctx.createLinearGradient(0, 300, 0, 900); fg.addColorStop(0, 'rgba(150,140,150,0)'); fg.addColorStop(.5, 'rgba(150,140,150,1)'); fg.addColorStop(1, 'rgba(150,140,150,0)'); ctx.fillStyle = fg; ctx.fillRect(0, 300, W, 600); ctx.restore();
  post(ctx, FRAME, {vignette: .85});
};

// 28. End card (logo + space for end-screen elements)
SCENES.endcard = (ctx, t, d) => {
  ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
  glow(ctx, W / 2, H / 2, 900, 'rgba(150,70,25,.3)');
  const a = ramp(t, .2, 1.4), out = ramp(t, 4.2, 5.4);
  const lift = easeInOut(out);
  if (IMGS.logo) { ctx.save(); ctx.globalAlpha = a; const s = lerp(300, 190, lift); const y = lerp(H / 2 - 90, 200, lift);
    ctx.beginPath(); ctx.arc(W / 2, y, s / 2, 0, 7); ctx.clip(); ctx.drawImage(IMGS.logo, W / 2 - s / 2, y - s / 2, s, s); ctx.restore(); }
  title(ctx, 'UNWRITTEN TRIBES', W / 2, lerp(H / 2 + 120, 360, lift), lerp(72, 44, lift), a, {spacing: .12});
  title(ctx, 'The history they left out', W / 2, lerp(H / 2 + 200, 420, lift), lerp(40, 30, lift), ramp(t, 1, 2), {font: 'Cormorant', weight: 600, italic: true, color: '#E9CFA4', spacing: .02});
  dust(ctx, t, 28, 80, {alpha: .35, speed: 5});
  post(ctx, FRAME, {vignette: .8, fade: 1 - smooth(t / .6)});
};

// Short-only native vertical end card
SCENES.shortend = (ctx, t, d) => {
  const W2 = 1080, H2 = 1920;
  ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W2, H2);
  glow(ctx, W2 / 2, 800, 900, 'rgba(160,80,30,.4)');
  if (IMGS.logo) { ctx.save(); ctx.globalAlpha = ramp(t, 0, .5); ctx.beginPath(); ctx.arc(W2 / 2, 620, 170, 0, 7); ctx.clip(); ctx.drawImage(IMGS.logo, W2 / 2 - 170, 450, 340, 340); ctx.restore(); }
  ctx.save(); ctx.textAlign = 'center'; ctx.globalAlpha = ramp(t, .2, .7);
  ctx.font = '800 84px Montserrat'; ctx.lineWidth = 12; ctx.strokeStyle = '#000'; ctx.lineJoin = 'round';
  ctx.strokeText('FULL STORY', W2 / 2, 960); ctx.fillStyle = '#FFD36A'; ctx.fillText('FULL STORY', W2 / 2, 960);
  ctx.font = '800 54px Montserrat'; ctx.strokeText('ON THE CHANNEL', W2 / 2, 1040); ctx.fillStyle = '#fff'; ctx.fillText('ON THE CHANNEL', W2 / 2, 1040);
  const b = Math.sin(t * 6) * 14; ctx.fillStyle = '#FFD36A'; ctx.beginPath(); ctx.moveTo(W2 / 2 - 60, 1560 + b); ctx.lineTo(W2 / 2 + 60, 1560 + b); ctx.lineTo(W2 / 2, 1660 + b); ctx.fill();
  ctx.restore();
  dust(ctx, t, 77, 60, {alpha: .4, speed: 6, area: [0, 0, W2, H2]});
};
