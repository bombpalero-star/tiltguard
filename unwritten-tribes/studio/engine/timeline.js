// node engine/timeline.js ep01 [cut]   cut = long (spec.json) | short (spec_short.json)
const fs = require('fs'), path = require('path');
const ep = process.argv[2], cut = process.argv[3] || 'long';
const spec = JSON.parse(fs.readFileSync(path.join(ep, cut === 'long' ? 'spec.json' : `spec_${cut}.json`)));
const build = path.join('build', path.basename(ep));
const timing = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(build, 'vo', 'timing.json'))).map(x => [x.id, x.dur]));
const vo = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(ep, 'vo.json'))).map(x => [x.id, x.text]));
let t = 0; const scenes = [];
for (const s of spec) {
  const vd = s.vo ? timing[s.vo] : 0, dur = (s.pre || 0) + vd + (s.post || 0) + (s.extra || 0);
  scenes.push({...s, start: +t.toFixed(3), dur: +dur.toFixed(3), voStart: +(t + (s.pre || 0)).toFixed(3), voDur: vd, text: s.vo ? vo[s.vo] : ''});
  t += dur;
}
fs.writeFileSync(path.join(build, `timeline_${cut}.json`), JSON.stringify({cut, total: +t.toFixed(3), scenes}, null, 1));
console.log(cut, 'total', t.toFixed(2), 's,', scenes.length, 'scenes');
