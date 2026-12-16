"""EP01 score + SFX cue sheet, driven by build/ep01/timeline.json."""
import json, sys, numpy as np, soundfile as sf
sys.path.insert(0, 'engine')
from sound import *

B = 'build/ep01'
tl = json.load(open(f'{B}/timeline.json')); S = {s['scene']: s for s in tl['scenes']}
T = tl['total']
music, sfx, vo = buf(T), buf(T), buf(T)

def st(name): return S[name]['start']
def du(name): return S[name]['dur']

# ---------- VOICE ----------
for s in tl['scenes']:
    if s.get('vo'):
        v, sr = sf.read(f"{B}/vo/{s['vo']}.wav")
        place(vo, voice_chain(v, sr), s['voStart'])

# ---------- MUSIC ----------
# gates: D minor bed + slow heartbeat drum + kora motif
place(music, drone('D2', du('gates') + 2, a=1.5), 0, .9)
place(music, pad(['D3', 'A3', 'F4'], du('gates') + 1.5, a=2, r=1.5), 0, .7)
for i, b in enumerate(np.arange(1.0, du('gates'), 1.6)): place(music, drum(.8), b, .45 if i else .7)
motif = ['D4', 'F4', 'A4', 'G4', 'F4', 'E4', 'D4']
for i, n in enumerate(motif): place(music, pluck(n, 2.4, .6), 1.6 + i * .42, .55, pan=-.3 + .1 * i)
# scales: tension rises (Bb -> Gm), drums accelerate
s0, d = st('scales'), du('scales')
place(music, pad(['Bb2', 'F3', 'D4'], d * .55 + 1.5, a=.8, r=1.2), s0, .8)
place(music, pad(['G2', 'D3', 'Bb3', 'Eb4'], d * .5 + 1, a=1.2, r=.6), s0 + d * .5, .85)
t = s0 + .2; gap = .9
while t < s0 + d - .3: place(music, drum(.6), t, .5); t += gap; gap = max(.28, gap * .86)
for i, n in enumerate(['A4', 'Bb4', 'A4', 'G4', 'A4', 'D5']): place(music, pluck(n, 1.6, .8), s0 + 1 + i * .55, .4, pan=.3)
place(sfx, whoosh(1.1, True), s0 + d - 1.0, .7)
# market: music drops out -> almost silence (only low drone tail)
place(music, drone('D1', du('market') + 1, a=.3, r=2), st('market'), .5)
# throne: suspense drone, minor second rub, silence beat at end
s0, d = st('throne'), du('throne')
place(music, drone('D1', d, a=1.5, r=1.2), s0, .8)
place(music, pad(['D3', 'Eb3', 'A3'], d - 1.4, a=3, r=1.5, bright=700), s0, .6)
place(sfx, boom(3), s0 + 1.6, .55)  # WHO WAS HE?
# reveal: big hit + D major-ish lift (Dm -> F -> D)
s0, d = st('reveal'), du('reveal')
place(sfx, whoosh(1.4, True), s0 - 1.3, .6)
place(music, drum(1.6, 3), s0 + .15, 1.0); place(sfx, boom(4), s0 + .15, .8)
place(music, pad(['F2', 'C3', 'A3', 'F4'], d * .5 + 1, a=.6, r=1), s0, .9)
place(music, pad(['D2', 'A2', 'F#3', 'D4'], d * .55 + 2, a=1.2, r=2), s0 + d * .45, .95)
for i, n in enumerate(['D5', 'A4', 'F#4', 'D4', 'A3']): place(music, pluck(n, 3, .9), s0 + 1.4 + i * .3, .45, pan=.2 - .1 * i)
# map: warm kora arpeggio over Dm - Bb - F - C
s0, d = st('map'), du('map')
chords = [['D3', 'A3', 'F4'], ['Bb2', 'F3', 'D4'], ['F2', 'C3', 'A3'], ['C3', 'G3', 'E4']]
arps = [['D4', 'F4', 'A4', 'D5'], ['Bb3', 'D4', 'F4', 'Bb4'], ['F4', 'A4', 'C5', 'F5'], ['C4', 'E4', 'G4', 'C5']]
seg = d / 4
for k in range(4):
    place(music, pad(chords[k], seg + 1.2, a=.8, r=1.2, bright=1600), s0 + k * seg, .6)
    for j in range(8): place(music, pluck(arps[k][j % 4], 1.8, .7), s0 + k * seg + j * seg / 8, .32, pan=(-.4 if j % 2 else .4))
place(music, drum(1.2), s0, .5)
place(sfx, paper(.9), s0 + .1, .45)

# ---------- SFX ----------
place(sfx, wind(du('gates') + du('scales') * .2 + 1, 1.0), 0, .55)
place(sfx, camel_bells(du('gates'), 1.4), .6, .6, pan=-.2)
place(sfx, gold_rain(du('scales') - .4, 1.0), st('scales') + .3, .42)
place(sfx, crowd(1.8) * env(int(1.8 * SR), .1, 1.4), st('market'), .9)  # crowd falls silent
place(sfx, wind(du('market') + .5, .6), st('market'), .45)
place(sfx, camel_bells(du('market'), .8), st('market') + .4, .35, pan=.5)
place(sfx, wind(du('throne'), .25), st('throne'), .3)

# ---------- MIX ----------
music *= duck_curve(vo, -8)[:, None]
music = reverb(music, 3.0, .25)
mix = vo * 1.0 + music * .55 + sfx * .7
# fade in/out
n = len(mix); mix[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))[:, None]
mix = mix[:int(T * SR)]
mix /= np.max(np.abs(mix)) + 1e-9; mix *= .89
sf.write(f'{B}/mix.wav', mix, SR, subtype='PCM_24')
print('mix written', round(len(mix) / SR, 2), 's')
