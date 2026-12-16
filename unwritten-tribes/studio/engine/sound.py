"""Procedural score + sound design + mix. Everything synthesized; no third-party audio."""
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
_rng = np.random.default_rng(7)


def buf(sec):
    return np.zeros((int(sec * SR) + SR, 2))


def place(dst, x, t, gain=1.0, pan=0.0):
    """Mix mono/stereo x into dst at time t (s). pan -1..1."""
    if x.ndim == 1:
        l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
        x = np.stack([x * l, x * r], 1) * np.sqrt(2)
    i = int(t * SR)
    if i >= len(dst): return
    n = min(len(x), len(dst) - i)
    dst[i:i + n] += x[:n] * gain


def env(n, a, r, sus=None):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 2
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def bp(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'); return signal.sosfilt(sos, x)


def lp(x, f, order=2):
    sos = signal.butter(order, f, 'lowpass', fs=SR, output='sos'); return signal.sosfilt(sos, x, axis=0)


def hp(x, f, order=2):
    sos = signal.butter(order, f, 'highpass', fs=SR, output='sos'); return signal.sosfilt(sos, x, axis=0)


def noise(sec):
    return _rng.standard_normal(int(sec * SR))


def hz(note):  # 'D2', 'Bb1', 'F#3'
    names = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
    n, o = note[:-1], int(note[-1])
    return 440 * 2 ** ((names[n] + 12 * (o + 1) - 69) / 12)


# ---------------- instruments ----------------
def pad(notes, sec, a=2.5, r=3.0, bright=1200):
    """Warm detuned pad (stereo)."""
    n = int(sec * SR); t = np.arange(n) / SR; out = np.zeros((n, 2))
    for k, nt in enumerate(notes):
        f = hz(nt)
        for ch, det in enumerate((-0.11, 0.13)):
            ph = 2 * np.pi * (f * (1 + det / 100) * t + 0.3 * np.sin(2 * np.pi * 0.1 * t + k))
            w = sum(np.sin(ph * h) / h ** 1.3 for h in range(1, 7))
            out[:, ch] += w / len(notes)
    out = lp(out, bright)
    return out * env(n, a, r)[:, None] * 0.5


def drone(note, sec, a=3, r=3):
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(note)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.003 * t) + 0.25 * np.sin(2 * np.pi * f * 3.01 * t)
    x *= 1 + 0.15 * np.sin(2 * np.pi * 0.07 * t)
    return x * env(n, a, r) * 0.35


def pluck(note, dur=2.5, bright=0.5):
    """Karplus-Strong string (kora-like)."""
    f = hz(note); n = int(dur * SR); p = int(SR / f)
    b = _rng.uniform(-1, 1, p); b = lp(b, 2000 + 6000 * bright)
    y = np.zeros(n); y[:p] = b
    for i in range(p, n):
        y[i] = 0.996 * 0.5 * (y[i - p] + y[i - p - 1])
    y = hp(y, 80)
    return y * env(n, 0.002, 0.4) * 0.5


def drum(low=1.0, dur=1.6):
    """Low frame drum / taiko-ish hit."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = 45 + 80 * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (3.2 / low))
    skin = bp(noise(dur), 150, 1200) * np.exp(-t * 30) * 0.3
    return (body + skin) * 0.9


def boom(dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 32 + 50 * np.exp(-t * 4)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2)
    x += lp(noise(dur), 300) * np.exp(-t * 3) * 0.25
    return x * 0.9


def whoosh(dur=1.2, rise=True):
    n = int(dur * SR); x = noise(dur); out = np.zeros(n)
    seg = 2048
    for i in range(0, n, seg):
        k = i / n if rise else 1 - i / n
        c = 300 + 3500 * k
        out[i:i + seg] = bp(x[i:i + seg], c * 0.6, min(c * 1.6, 20000))[:len(out[i:i + seg])]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * e * 0.35


def wind(sec, strength=1.0):
    x = lp(noise(sec), 600)
    t = np.arange(len(x)) / SR
    m = 0.6 + 0.4 * np.sin(2 * np.pi * 0.08 * t) * np.sin(2 * np.pi * 0.031 * t + 1)
    whistle = bp(noise(sec), 700, 1100) * 0.15 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
    y = (x * 0.6 + whistle) * m * strength
    return np.stack([y, np.roll(y, 2400)], 1) * 0.5


def bell(f0=900, dur=1.4):
    n = int(dur * SR); t = np.arange(n) / SR
    parts = [(1, 1), (2.76, .5), (5.4, .3), (8.93, .15)]
    x = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t * (3 + r * 1.5)) for r, a in parts)
    return x * 0.15


def camel_bells(sec, density=1.2):
    out = np.zeros(int(sec * SR)); t = 0
    while t < sec - 1.5:
        b = bell(_rng.uniform(700, 1300), 1.2); i = int(t * SR); out[i:i + len(b)] += b[:len(out) - i] * _rng.uniform(.4, 1)
        t += _rng.exponential(1 / density) + 0.15
    return out


def gold_rain(sec, intensity=1.0):
    n = int(sec * SR); out = np.zeros(n)
    k = int(sec * 260 * intensity)
    for _ in range(k):
        i = _rng.integers(0, n - 3000); f = _rng.uniform(2500, 9000); m = int(SR * _rng.uniform(.01, .05)); tt = np.arange(m) / SR
        out[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 120) * _rng.uniform(.05, .25)
    hiss = bp(noise(sec), 4000, 10000) * 0.012
    return (out + hiss) * env(n, .4, .8)


def crowd(sec):
    voices = sum(bp(noise(sec), lo, lo * 2.2) * (0.5 + 0.5 * np.sin(2 * np.pi * _rng.uniform(1, 4) * np.arange(int(sec * SR)) / SR + _rng.uniform(0, 6)))
                 for lo in (250, 320, 410, 520, 650))
    return voices * 0.12


def paper(dur=0.8):
    x = hp(noise(dur), 1500) * np.exp(-np.arange(int(dur * SR)) / SR * 6)
    return x * (np.abs(np.sin(np.linspace(0, 40, len(x)))) ** 4) * 0.3


def reverb(x, length=2.2, wet=0.18):
    n = int(length * SR); ir = noise(length) * np.exp(-np.linspace(0, 7, n)); ir = lp(ir, 5000)
    ir /= np.sqrt(np.sum(ir ** 2))
    if x.ndim == 1: x = np.stack([x, x], 1)
    y = np.stack([signal.fftconvolve(x[:, c], ir if c == 0 else np.roll(ir, 400))[:len(x)] for c in range(2)], 1)
    return x * (1 - wet) + y * wet


# ---------------- voice ----------------
def voice_chain(v, sr):
    if sr != SR: v = signal.resample_poly(v, SR, sr)
    v = hp(v, 75)
    # gentle low-mid warmth + presence
    v = v + 0.25 * bp(v, 120, 300) + 0.15 * bp(v, 2500, 5000)
    # soft compression
    env_ = np.abs(signal.hilbert(v)); env_ = lp(env_, 15)
    g = np.minimum(1, (0.25 / np.maximum(env_, 1e-4)) ** 0.4); v = v * g
    v = v / (np.max(np.abs(v)) + 1e-9) * 0.9
    st = reverb(v, 1.2, 0.07)
    return st


def duck_curve(vo_track, depth_db=-9, attack=0.08, release=0.6):
    a = np.abs(vo_track).max(1)
    a = lp(a, 8)
    on = (a > 0.02).astype(float)
    # smooth with asymmetric slew
    out = np.zeros_like(on); g = 0
    ka, kr = 1 / (attack * SR), 1 / (release * SR)
    for i in range(0, len(on), 64):
        tgt = on[i]
        g = g + (tgt - g) * min(1, (ka if tgt > g else kr) * 64)
        out[i:i + 64] = g
    return 10 ** (depth_db * out / 20)
