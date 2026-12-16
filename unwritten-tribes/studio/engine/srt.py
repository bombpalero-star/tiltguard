"""Build an SRT from timeline voice lines. usage: python engine/srt.py ep01 long"""
import json, re, sys
ep, cut = sys.argv[1], sys.argv[2]
tl = json.load(open(f'build/{ep}/timeline_{cut}.json'))

def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def chunks(text, maxc=84):
    parts = re.split(r'(?<=[.!?;])\s+', text.strip()); out = []
    for p in parts:
        while len(p) > maxc:
            cut_at = p.rfind(',', 0, maxc); cut_at = cut_at if cut_at > 20 else p.rfind(' ', 0, maxc)
            out.append(p[:cut_at + 1].strip()); p = p[cut_at + 1:].strip()
        if p: out.append(p)
    return out

cues = []
for s in tl['scenes']:
    if not s.get('text'): continue
    cs = chunks(s['text']); total = sum(len(c) for c in cs); t = s['voStart']
    for c in cs:
        d = s['voDur'] * len(c) / total; cues.append((t, t + d, c)); t += d
with open(f'build/{ep}/{ep}_{cut}.srt', 'w') as f:
    for i, (a, b, c) in enumerate(cues, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
print(len(cues), 'cues')
