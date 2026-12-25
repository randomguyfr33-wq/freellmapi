"""Animated short-form documentary delivery for the ElevenLabs voice.

Switch it on in settings.json:  "voice": {"provider": "elevenlabs", "delivery": "documentary"}
make_voice.py then calls make() here; every other voice and setting works as before.

1. The script is read by eleven_v3 in one take, so the phrases flow into each other.
   Put a directed copy next to script.txt as script_acted.txt to control the acting: the same words, with CAPITALS on
   the words to stress, commas or ! where a full stop would leave a hole, and [excited] style notes (they are not spoken).
2. Long silences are shortened to about 0.13 s; breaths, consonants and word speed are left alone.
3. Every take is brought to the same pitch centre and its swings are widened a little (formants stay put, so it is still the same voice).
4. Light studio chain: rumble and boxiness out, gentle top end, de-esser, soft compression, level.

Needs numpy, soundfile, praat-parselmouth and ffmpeg.
"""
import json
import os
import re
import subprocess
import urllib.error
import urllib.request

import numpy as np

SR = 48000
CENTRE = 143, 215                                  # Hz, every take is brought to it: low voices, high voices
WIDE_UP, WIDE_DOWN, TEMPO = 1.18, 1.12, 0.93       # pitch swings above and below the centre, reading pace
CHAIN = ("highpass=f=75,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=420:t=q:w=1.1:g=-2.5,equalizer=f=1600:t=q:w=1:g=-1.2,"
         "equalizer=f=3200:t=q:w=1:g=0.8,highshelf=f=6500:g=4.5,equalizer=f=11500:t=q:w=1:g=-2.5,deesser=i=0.35:m=0.5:f=0.5,"
         "acompressor=threshold=-20dB:ratio=2:attack=12:release=140:makeup=1.5,alimiter=limit=0.8:attack=3:release=60,"
         "volume=-2dB,loudnorm=I=-16:TP=-1.5:LRA=11:linear=true,aresample=48000")


def words(s):
    return re.sub(r"[^\w ]", "", re.sub(r"\[.*?\]", " ", s).lower().replace("-", " ")).split()


def directed(text, clip):
    p = os.path.join(clip, "script_acted.txt")
    if os.path.exists(p):
        acted = open(p, encoding="utf8").read().strip()
        if words(acted) != words(text):
            raise RuntimeError("script_acted.txt does not have the same words as script.txt")
        return " ".join(acted.split())
    return " ".join("[excited] " + " ".join(q.split()) for q in re.split(r"\n\s*\n", text) if q.strip())


def record(text, voice, key):
    body = dict(text=text, model_id="eleven_v3", voice_settings=dict(stability=0.0, similarity_boost=0.75))
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128" % voice,
                                 data=json.dumps(body).encode(),
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        mp3 = urllib.request.urlopen(req, timeout=300).read()
    except urllib.error.HTTPError as e:
        raise RuntimeError("ElevenLabs said no (HTTP %d): %s" % (e.code, e.read()[:300].decode("utf8", "replace")))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         input=mp3, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def silences(x, under=31, least=.14):
    w = SR // 100
    n = len(x) // w
    e = 20 * np.log10(np.convolve(np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, 1) + 1e-12), np.ones(3) / 3, "same"))
    q = np.r_[False, e < np.percentile(e, 95) - under, False]
    edge = np.flatnonzero(np.diff(q.astype(int)))
    return [(a * .01, b * .01) for a, b in zip(edge[::2], edge[1::2]) if (b - a) * .01 >= least]


def tighten(x):
    f = np.linspace(0, 1, int(.006 * SR))
    out, pos, y = [], 0, x.copy()
    for s, e in silences(y):
        half = min(.13, .10 + .06 * (e - s)) / 2
        a = y[pos:int((s + half) * SR)]
        if s < .05 or e > len(y) / SR - .05 or len(a) <= len(f):
            continue
        a = a.copy()
        a[-len(f):] *= f[::-1]
        out.append(a)
        pos = int((e - half) * SR)
        y[pos:pos + len(f)] *= f
    return np.concatenate(out + [y[pos:]])


def animate(x, mid=None):
    import parselmouth
    from parselmouth.praat import call
    m = call(parselmouth.Sound(x, SR), "To Manipulation", .01, 75, 340)
    pt = call(m, "Extract pitch tier")
    pts = [(call(pt, "Get time from index", i), call(pt, "Get value at index", i))
           for i in range(1, call(pt, "Get number of points") + 1)]
    v = np.array([q for _, q in pts])
    v = np.array([np.median(v[max(0, i - 2):i + 3]) for i in range(len(v))])
    mid, end = mid or np.median(v), len(x) / SR   # pass one mid for all lines of a film to keep them consistent
    centre = mid * np.clip(CENTRE[int(mid > 175)] / mid, .84, 1.22)   # never far enough to sound like someone else
    call(pt, "Remove points between", 0, end)
    for (t, _), q in zip(pts, v):
        u = 12 * np.log2(q / mid)
        u *= WIDE_UP if u > 0 else WIDE_DOWN
        u = u if u <= 12 else 12 + (u - 12) * .4
        call(pt, "Add point", t, float(np.clip(centre * 2 ** (u / 12), 80, 335 if centre < 175 else 480)))
    call([pt, m], "Replace pitch tier")
    d = call("Create DurationTier", "d", 0, end)
    call(d, "Add point", end / 2, 1 / TEMPO)
    call([d, m], "Replace duration tier")
    return call(m, "Get resynthesis (overlap-add)").values[0]


def make(text, voice, key, clip, out_dir):
    x = record(directed(text, clip), voice, key)
    y = animate(tighten(x))
    path = os.path.join(out_dir, "vo_raw.wav")
    y = (y / max(1e-9, np.abs(y).max()) * .8).astype(np.float32)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0", "-af", CHAIN,
                    "-ac", "1", path], input=y.tobytes(), check=True)
    return path
