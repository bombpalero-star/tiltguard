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
  title(ctx, 'MANSA MUSA', W / 2, H - 205, 120, ramp(t, 1.4, 3.0), {spacing: .12});
  title(ctx, 'RULER OF THE MALI EMPIRE  ·  c. 1312 – 1337', W / 2, H - 110, 30, ramp(t, 2.4, 3.8), {color: '#E9CFA4', spacing: .3, shadow: false});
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
