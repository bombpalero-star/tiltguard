// node engine/render.js ep01 [--preview t1,t2,...] [--fps 30]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path'); const {spawn} = require('child_process');
const ep = process.argv[2]; const args = process.argv.slice(3);
const prev = args.includes('--preview') ? args[args.indexOf('--preview') + 1].split(',').map(Number) : null;
const fps = args.includes('--fps') ? +args[args.indexOf('--fps') + 1] : 30;
const cut = args.includes('--cut') ? args[args.indexOf('--cut') + 1] : 'long';
const FW = cut === 'short' ? 1080 : 1920, FH = cut === 'short' ? 1920 : 1080;
const build = path.resolve('build', path.basename(ep)); const tl = JSON.parse(fs.readFileSync(path.join(build, `timeline_${cut}.json`)));
(async () => {
  const b = await chromium.launch({args: ['--disable-gpu-vsync', '--allow-file-access-from-files', '--disable-web-security']}); const p = await b.newPage({viewport: {width: FW, height: FH}});
  p.on('pageerror', e => { console.error('PAGE ERROR', e.message); process.exit(1); });
  await p.goto('file://' + path.resolve('engine/player.html') + '?ep=' + path.basename(ep) + '&mode=' + cut); await p.waitForFunction(() => typeof SCENES !== 'undefined');
  await p.evaluate(tl => setup(tl), tl);
  const grab = async () => Buffer.from((await p.evaluate(() => document.getElementById('c').toDataURL('image/jpeg', .93))).split(',')[1], 'base64');
  if (prev) {
    fs.mkdirSync(path.join(build, 'preview'), {recursive: true});
    for (const t of prev) { await p.evaluate(([T, f]) => renderAt(T, f), [t, Math.round(t * fps)]); fs.writeFileSync(path.join(build, 'preview', `${cut}_t${t}.jpg`), await grab()); }
    console.log('previews done'); await b.close(); return;
  }
  const N = Math.ceil(tl.total * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', path.join(build, `video_${cut}.mp4`)], {stdio: ['pipe', 'inherit', 'inherit']});
  const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    await p.evaluate(([T, f]) => renderAt(T, f), [i / fps, i]);
    const buf = await grab(); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i}/${N}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('video done', ((Date.now() - t0) / 1000).toFixed(0), 's');
})();
