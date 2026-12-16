"""Generic score + SFX from a timeline's per-scene `mood` and `sfx` fields.
usage: python engine/score.py ep01 long|short
"""
import json, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from sound import *

ep, cut = sys.argv[1], sys.argv[2]
B = f'build/{os.path.basename(ep)}'
tl = json.load(open(f'{B}/timeline_{cut}.json')); T = tl['total']
music, sfx, vo = buf(T), buf(T), buf(T)

# ---------- voice ----------
for s in tl['scenes']:
    if s.get('vo'):
        v, sr = sf.read(f"{B}/vo/{s['vo']}.wav")
        place(vo, voice_chain(v, sr), s['voStart'])

# ---------- music by mood ----------
KORA_MOTIF = ['D4', 'F4', 'A4', 'G4', 'F4', 'E4', 'D4']


def kora_arp(s0, d, chords_arps, gain=.32):
    seg = d / len(chords_arps)
    for k, (ch, arp) in enumerate(chords_arps):
        place(music, pad(ch, seg + 1.4, a=.8, r=1.2, bright=1600), s0 + k * seg, .55)
        n = max(4, int(seg / .42))
        for j in range(n): place(music, pluck(arp[j % len(arp)], 1.8, .7), s0 + k * seg + j * seg / n, gain, pan=(-.4 if j % 2 else .4))


def mood(m, s0, d, idx):
    if m == 'desert':
        place(music, drone('D2', d + 2, a=1.2, r=2), s0, .85)
        place(music, pad(['D3', 'A3', 'F4'], d + 1.5, a=1.5, r=1.5), s0, .6)
        for i, b in enumerate(np.arange(.6, d, 1.6)): place(music, drum(.8), s0 + b, .4)
        for i, n in enumerate(KORA_MOTIF): place(music, pluck(n, 2.4, .6), s0 + .8 + i * .42, .5, pan=-.3 + .1 * i)
    elif m == 'tension':
        place(music, pad(['Bb2', 'F3', 'D4'], d * .55 + 1.5, a=.8, r=1.2), s0, .8)
        place(music, pad(['G2', 'D3', 'Bb3', 'Eb4'], d * .5 + 1, a=1.2, r=.8), s0 + d * .5, .85)
        t = s0 + .2; gap = .9
        while t < s0 + d - .3: place(music, drum(.6), t, .45); t += gap; gap = max(.3, gap * .88)
        for i, n in enumerate(['A4', 'Bb4', 'A4', 'G4', 'A4', 'D5']): place(music, pluck(n, 1.6, .8), s0 + .8 + i * .55, .35, pan=.3)
    elif m == 'silence':
        place(music, drone('D1', d + 1, a=.3, r=1.5), s0, .45)
    elif m == 'suspense':
        place(music, drone('D1', d + .5, a=1.0, r=1.2), s0, .8)
        place(music, pad(['D3', 'Eb3', 'A3'], d, a=2.0, r=1.5, bright=700), s0, .55)
    elif m == 'reveal':
        place(music, drum(1.6, 3), s0 + .15, 1.0)
        place(music, pad(['F2', 'C3', 'A3', 'F4'], d * .5 + 1, a=.6, r=1), s0, .9)
        place(music, pad(['D2', 'A2', 'F#3', 'D4'], d * .55 + 2, a=1.2, r=2), s0 + d * .45, .95)
        for i, n in enumerate(['D5', 'A4', 'F#4', 'D4', 'A3']): place(music, pluck(n, 3, .9), s0 + 1.4 + i * .3, .42, pan=.2 - .1 * i)
    elif m == 'warm':
        W = [(['D3', 'A3', 'F4'], ['D4', 'F4', 'A4', 'D5']), (['Bb2', 'F3', 'D4'], ['Bb3', 'D4', 'F4', 'Bb4']),
             (['F2', 'C3', 'A3'], ['F4', 'A4', 'C5', 'F5']), (['C3', 'G3', 'E4'], ['C4', 'E4', 'G4', 'C5'])]
        kora_arp(s0, d, W if d >= 9 else W[(idx % 2) * 2:(idx % 2) * 2 + 2])
        place(music, drum(1.2), s0, .4)
    elif m == 'epic':
        place(music, drone('D2', d + 1.5, a=.8, r=1.5), s0, .9)
        place(music, pad(['D3', 'A3', 'D4', 'F4'], d * .5 + 1, a=.8, r=1), s0, .75)
        place(music, pad(['C3', 'G3', 'C4', 'E4'], d * .55 + 1.5, a=1, r=1.5), s0 + d * .5, .75)
        for b in np.arange(0, d, .8): place(music, drum(.9 if int(b / .8) % 2 == 0 else .5), s0 + b, .55 if int(b / .8) % 4 == 0 else .35)
        for i, n in enumerate(['D4', 'A4', 'D5', 'C5', 'A4', 'G4', 'A4']): place(music, pluck(n, 2.2, .7), s0 + .5 + i * .6, .38, pan=.3 - .1 * i)
    elif m == 'sad':
        place(music, pad(['D3', 'F3', 'A3'], d * .5 + 1.5, a=1.5, r=1.5, bright=900), s0, .75)
        place(music, pad(['Bb2', 'D3', 'G3'], d * .55 + 1.5, a=1.5, r=2, bright=900), s0 + d * .5, .75)
        for i, n in enumerate(['A4', 'F4', 'E4', 'D4']): place(music, pluck(n, 3, .4), s0 + .8 + i * 1.3, .35, pan=-.2)
    elif m == 'hope':
        kora_arp(s0, d, [(['F2', 'C3', 'A3'], ['F4', 'A4', 'C5', 'A4']), (['C3', 'G3', 'E4'], ['C4', 'E4', 'G4', 'E4']),
                         (['D3', 'A3', 'F4'], ['D4', 'F4', 'A4', 'F4']), (['Bb2', 'F3', 'D4'], ['Bb3', 'D4', 'F4', 'D4'])], gain=.34)
    elif m == 'mystery':
        place(music, drone('A1', d + 1.5, a=1.5, r=2), s0, .7)
        place(music, pad(['A3', 'E4', 'B4'], d + 1, a=2.5, r=2, bright=2500), s0, .4)
        for i in range(int(d / 1.7)): place(music, pluck(['E5', 'A4', 'B4', 'C5'][i % 4], 2.5, .9), s0 + .6 + i * 1.7, .25, pan=(-.5 if i % 2 else .5))
    elif m == 'ending':
        place(music, pad(['D2', 'A2', 'F#3', 'D4'], d, a=1.5, r=4), s0, .85)
        for i, n in enumerate(KORA_MOTIF[::-1]): place(music, pluck(n, 3, .6), s0 + .8 + i * .55, .45, pan=.3 - .1 * i)


for i, s in enumerate(tl['scenes']):
    mood(s.get('mood', 'silence'), s['start'], s['dur'], i)

# ---------- sfx ----------
for s in tl['scenes']:
    s0, d = s['start'], s['dur']
    for fx in s.get('sfx', []):
        name, _, at = fx.partition('@')
        off = float(at) if at else 0.0
        t0 = s0 + (off if off >= 0 else d + off)
        if name == 'wind': place(sfx, wind(d + 1, .9), s0, .5)
        elif name == 'bells': place(sfx, camel_bells(d, 1.2), s0 + .3, .5, pan=-.2)
        elif name == 'gold': place(sfx, gold_rain(max(d - .4, 1), 1.0), s0 + .3, .42)
        elif name == 'crowdfade': place(sfx, crowd(1.8) * env(int(1.8 * SR), .1, 1.4), s0, .9)
        elif name == 'crowd': place(sfx, crowd(d) * env(int(d * SR), .5, 1.0), s0, .45)
        elif name == 'paper': place(sfx, paper(.9), s0 + .1, .45)
        elif name == 'boom': place(sfx, boom(3.5), t0, .6)
        elif name == 'whoosh_in': place(sfx, whoosh(1.3, True), max(0, s0 - 1.1), .55)
        elif name == 'whoosh_out': place(sfx, whoosh(1.1, True), s0 + d - 1.0, .6)
        elif name == 'river': place(sfx, lp(noise(d), 1200) * .25 * (1 + .3 * np.sin(np.arange(int(d * SR)) / SR * 3)), s0, .5)
        elif name == 'sparkle': place(sfx, gold_rain(2.2, .7), t0, .4)
        elif name == 'horses':
            for b in np.arange(.3, d - .5, .55): place(sfx, bp(noise(.08), 80, 400) * np.exp(-np.arange(int(.08 * SR)) / SR * 50), s0 + b + np.random.uniform(0, .08), .5)
        elif name == 'candle':
            c = bp(noise(d), 800, 4000) * .03
            for k in range(int(d * 3)):
                i = np.random.randint(0, len(c) - 600); c[i:i + 400] += np.random.uniform(-.4, .4) * np.exp(-np.arange(400) / 60)
            place(sfx, c, s0, .5)
        elif name == 'quill':
            for k in np.arange(.6, d - .5, .23): place(sfx, bp(noise(.12), 2500, 7000) * np.hanning(int(.12 * SR)) * .3, s0 + k, .5)
        elif name == 'coins':
            for k in range(int(d * 4)): place(sfx, bell(np.random.uniform(2500, 4200), .35) * .8, s0 + np.random.uniform(.2, d - .4), .35, pan=np.random.uniform(-.6, .6))
        elif name == 'coins_few':
            for k in range(5): place(sfx, bell(np.random.uniform(2600, 3800), .4) * .8, s0 + 1 + k * 1.4, .3)
        elif name == 'waves':
            n = int((d + 1) * SR); x = lp(noise(d + 1), 900); tt = np.arange(n) / SR
            place(sfx, x * (.4 + .6 * np.sin(2 * np.pi * tt / 5.5) ** 2) * .5, s0, .7)

# ---------- mix ----------
music *= duck_curve(vo, -8)[:, None]
music = reverb(music, 3.0, .25)
mix = vo * 1.0 + hp(music, 40) * .42 + sfx * .65
mix = mix[:int(T * SR)]
f = int(.3 * SR); mix[:f] *= np.linspace(0, 1, f)[:, None]
f2 = int(2.5 * SR); mix[-f2:] *= np.linspace(1, 0, f2)[:, None]
mix /= np.max(np.abs(mix)) + 1e-9; mix *= .89
sf.write(f'{B}/mix_{cut}.wav', mix, SR, subtype='PCM_24')
print(cut, 'mix', round(len(mix) / SR, 2), 's')
