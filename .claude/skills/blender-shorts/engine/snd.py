"""Sound kit: every sound is generated. A film's mix.py does `from snd import *`, places sounds with put(bus, sound, time, gain, pan)
(m = music, f = effects, times in film seconds) and ends with save(). Gains that sit well: music notes .05, whoosh .15-.2, step .3, hit .5."""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
W = os.environ['FILMDIR']; J = json.load(open(W + '/timing.json')); D = J['D']; SR = 48000; N = int(D * SR); rn = np.random.default_rng(4); m = np.zeros((N, 2)); f = np.zeros((N, 2))
T = lambda d: np.arange(int(d * SR)) / SR
nz = lambda d: rn.standard_normal(int(d * SR))
hz = lambda k: 440 * 2 ** ((k - 69) / 12)          # MIDI note -> Hz
lp = lambda x, a: sosfilt(butter(2, a, 'low', fs=SR, output='sos'), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
norm = lambda x: x / (np.abs(x).max() + 1e-9)
def put(b, x, t, g=1, p=0): a = int(max(0, t) * SR); x = x[:max(0, N - a)]; b[a:a + len(x), 0] += x * g * (1 - p * .6); b[a:a + len(x), 1] += x * g * (1 + p * .6)
def pad(ks, d): t = T(d); x = sum(np.sin(2 * np.pi * hz(k) * t * (1 + .0006 * q) + q + .15 * np.sin(2 * np.pi * .23 * t + k)) * (.7 ** i) for i, k in enumerate(ks) for q in (-1, 1)); return x * np.minimum(1, t / .7) * np.minimum(1, (d - t) / .7)
def pl(k, d=1.6): t = T(d); return (np.sin(2 * np.pi * hz(k) * t) + .3 * np.sin(4 * np.pi * hz(k) * t)) * np.exp(-t / .45) * np.minimum(1, t / .004)       # soft pluck
def bo(f0, d, q): t = T(d); return np.sin(2 * np.pi * (f0 * t + 12 * (1 - np.exp(-t * 20)) / 20)) * np.exp(-t / q)                                              # low boom
def wh(d, a, b): t = T(d); return norm(bp(nz(d), a, b)) * np.sin(np.pi * t / d) ** 2                                                                           # whoosh
def click(a=2000, b=7000, d=.05, q=.01): return norm(bp(nz(d), a, b)) * np.exp(-T(d) / q)
def step(v=1): return v * norm(lp(nz(.16), 420) * np.exp(-T(.16) / .03) + .15 * bp(nz(.16), 900, 2600) * np.exp(-T(.16) / .018))
def tone(q, d, e): t = T(d); return np.sin(2 * np.pi * q * t) * np.exp(-t / e) * np.minimum(1, t / .002)
def thud(f0=70, q=.09, d=.5): t = T(d); return np.sin(2 * np.pi * (f0 * t + 20 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t / q) + .25 * lp(nz(d), 900) * np.exp(-t / .03)
def music(sections, end=1.6):
    """sections: (start, end, chord notes, arpeggio notes or None, pulse 0/1) in film seconds"""
    for a, b, c, arp, pu in sections:
        put(m, pad(c, b - a + .7), max(0, a - .25), .05); i = 0; t = a
        while arp and t < min(b, D - end) - .1:
            put(m, pl(arp[i % len(arp)]), t, .055 * (1.25 if pu else .9), .5 * (-1) ** i)
            if pu and i % 2 == 0: put(m, bo(48, .5, .12), t, .17)
            i += 1; t += .43 if pu else .57
        put(m, bo(48, .9, .2), a, .26)
def compress(x, th=.12, r=3):
    e = np.sqrt(np.maximum(sosfilt(butter(1, 12, 'low', fs=SR, output='sos'), x ** 2), 1e-9)); return x * np.where(e > th, (e / th) ** (1 / r - 1), 1)
def save():
    global m, f
    put(f, lp(nz(D), 220), 0, .006); v = compress(sf.read(W + '/voice.wav')[0][:N]); v *= .16 / np.sqrt(np.mean(v[np.abs(v) > .01] ** 2)); e = np.clip(fftconvolve(np.abs(v), np.ones(4800) / 4800, 'same') / .03, 0, 1); h = np.hanning(9600); e = np.clip(fftconvolve(e, h / h.sum(), 'same'), 0, 1)
    m *= .06 / np.sqrt(np.mean(m ** 2) + 1e-12); m *= (1 - .45 * e)[:, None]; f *= (1 - .3 * e)[:, None]; o = np.tanh((m + f + v[:, None]) * 1.1) / 1.1; o[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR))[:, None]; sf.write(W + '/mix.wav', o, SR)
    print('voice .16  music %.3f (aim .03-.05)  effects %.3f (aim .015-.035)  peak %.2f' % (np.sqrt(np.mean(m ** 2)), np.sqrt(np.mean(f ** 2)), abs(o).max()))
# ready-made sounds: each takes the film time first, then length and loudness
def cutsound(St):  # a soft whoosh into every cut
    for i, t in enumerate(St[1:]): put(f, wh(.40, 280 + i % 3 * 90, 2300 + i % 4 * 260), t - .22, .15 if i % 2 else .19, .3 * (-1) ** i)
def crick(t0, d, g=.03):
    r = np.random.default_rng(int(t0 * 10))
    for k in range(int(d / .42)):
        for j in range(3): put(f, tone(4300 + 60 * (k % 3), .05, .016), t0 + k * .42 + j * .055 + r.uniform(0, .05), g, r.uniform(-.8, .8))
def surf(t0, d, g=.05): t = T(d); put(f, norm(lp(nz(d), 900) + .3 * bp(nz(d), 1500, 5000)) * np.sin(np.pi * t / d) ** .7 * (.6 + .4 * np.sin(2 * np.pi * .45 * t)), t0, g)
def wind(t0, d, g=.09, a=300, b=1500): t = T(d); put(f, norm(bp(nz(d), a, b)) * (.6 + .4 * np.sin(2 * np.pi * .6 * t + 1)) * np.sin(np.pi * t / d) ** .6, t0, g)
def sweep(t0, d, f0, f1, g=.14): t = T(d); put(f, np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * t / d) / SR) * np.sin(np.pi * t / d) ** 1.2, t0, g)
def rumble(t0, d, g=.2, q=140): t = T(d); put(f, norm(lp(nz(d), q)) * np.minimum(1, t / .25) * np.minimum(1, (d - t) / .4), t0, g)
def hit(t0, g=.55): put(f, thud(46, .22, .9), t0, g)
def ding(t0, k=84, g=.09, p=0): put(f, tone(hz(k), .8, .2), t0, g, p)
def tick(t0, n, gap, g=.13): [put(f, click(2600, 6500, .03, .005), t0 + i * gap, g) for i in range(n)]
def chirp(t0, g=.06, p=0, q=3300): t = T(.13); put(f, np.sin(2 * np.pi * np.cumsum(q + 900 * np.sin(2 * np.pi * 16 * t)) / SR) * np.sin(np.pi * t / .13), t0, g, p)
def bubbles(t0, d, g=.04):
    r = np.random.default_rng(int(t0 * 7))
    for _ in range(int(d * 9)): q = r.uniform(300, 900); t = T(.09); put(f, np.sin(2 * np.pi * (q * t + q * 3 * t * t)) * np.exp(-t / .03), t0 + r.uniform(0, d), g * r.uniform(.4, 1), r.uniform(-.7, .7))
