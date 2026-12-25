"""narrate.py <film> [--redo]  : ZACH D voice. Reads films/<film>/script.py (L, ACTED), records two takes, keeps the livelier version of
each line, shapes it, checks every word -> ~/shorts/films/<film>/voice.wav + timing.json (D, CAP captions, Q phrase starts, WORDS)."""
import difflib, json, os, re, subprocess, sys, urllib.error, urllib.request
import numpy as np, soundfile as sf
E = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get('SHORTS', os.path.expanduser('~/shorts')); film = sys.argv[1]; W = f'{R}/films/{film}'; F = f'{E}/../films/{film}'
sys.path[:0] = [E + '/../../documentary-voice', E + '/../../../kit']; import documentary as D, words as K
VOICE = json.load(open(E + '/../../my-voices/voices.json'))['ZACH D']['voice_id']; SR = 48000; OFF = .12; TAIL = 2.0; os.makedirs(W, exist_ok=True)
g = {}; exec(open(F + '/script.py').read(), g); L, A = g['L'], g['ACTED']
nice = lambda s: s.replace("'", '\u2019'); ch = [[(q.split('~')[0].strip(), nice(q.split('~')[-1].strip())) for q in l.split('|')] for l in L]; plain = [' '.join(a for a, _ in l) for l in ch]
assert len(A) == len(L), 'ACTED needs one entry per line'
for i, (a, p) in enumerate(zip(A, plain)): assert D.words(a) == D.words(p), f'line {i}: ACTED has other words than L'
def rec(stab):
    p = f'{W}/take{int(stab * 10)}.wav'
    if '--redo' in sys.argv or not os.path.exists(p):
        b = dict(text=' '.join(A), model_id='eleven_v3', seed=7, voice_settings=dict(stability=stab, similarity_boost=.75))
        q = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128', data=json.dumps(b).encode(), headers={'xi-api-key': os.environ.get('ELEVENLABS_API_KEY') or 'placeholder', 'Content-Type': 'application/json'})
        with urllib.request.urlopen(q, timeout=300) as r: d = r.read(); print('take', stab, 'credits', r.headers.get('character-cost'))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'pipe:0', '-ac', '1', '-ar', str(SR), p], input=d, check=True)
    return p
def pitch(x):
    import parselmouth as pm
    f = pm.Sound(x, SR).to_pitch_ac(.01, 70, 15, True, .03, .5, .02, .35, .14, 420).selected_array['frequency']; return f[f > 0]
takes = []
for stab in (0.0, .5):   # one after the other, so that running low on credits still leaves one whole take
    try: takes.append(rec(stab))
    except urllib.error.HTTPError as e: print('take', stab, 'refused:', e.code, e.read()[:300])
if not takes: sys.exit('no narration recorded: tell the lead session, do not use another voice')
seg = []; full = ' '.join(plain); nw = [len(p.split()) for p in plain]
for p in takes:   # cut each take into lines at the silence before the line's first word
    x = sf.read(p)[0]; w = K.follow_script(K.recognise(K.load(p)), full); S = D.silences(x, 38, .07); cut = [0]; n = 0
    for c in nw[:-1]: n += c; t = float(w[n][1]); s = min((s for s in S if s[1] > cut[-1] + .3), key=lambda s: abs(s[1] - t) + (0 if s[1] - s[0] > .15 else .15)); cut.append(s[1] - .03)
    cut.append(len(x) / SR); seg.append([x[int(a * SR):int(b * SR)] for a, b in zip(cut, cut[1:])])
def score(x): f = pitch(x); s = 12 * np.log2(f / np.median(f)); return s.std() + .12 * np.ptp(np.percentile(s, [5, 95]))
parts = []
for i in range(len(L)):
    x = seg[g['TAKE'][i]][i] if i in g.get('TAKE', {}) else max((s[i] for s in seg), key=score);   # TAKE={line: 0 or 1} in script.py picks a take by hand
    x = x / np.sqrt(np.mean(x[abs(x) > .01] ** 2)) * .12; S = D.silences(x, 38, .07)
    a = S[0][1] - .02 if S and S[0][0] < .02 else 0; b = S[-1][0] + .05 if S and S[-1][1] > len(x) / SR - .03 else len(x) / SR; parts.append(D.tighten(x[int(max(0, a) * SR):int(b * SR)]))
mid = np.median(np.concatenate([pitch(p) for p in parts])); out = []; T = []; t = 0
for p in parts:
    y = D.animate(p, mid); T.append([t, t + len(y) / SR]); gap = np.zeros(int(.15 * SR)); out += [y, gap]; t += (len(y) + len(gap)) / SR
x = np.concatenate(out[:-1]); x = (x / abs(x).max() * .8).astype(np.float32)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', 'pipe:0', '-af', D.CHAIN, '-ac', '1', W + '/dry.wav'], input=x.tobytes(), check=True)
x = sf.read(W + '/dry.wav')[0]; DUR = round(max(OFF + len(x) / SR + TAIL, 61.2), 2); v = np.zeros(int(DUR * SR)); i = int(OFF * SR); v[i:i + len(x)] = x; sf.write(W + '/voice.wav', v, SR)
heard = K.recognise(K.load(W + '/voice.wav')); ws = K.follow_script(heard, full); n = 0; C = []; Q = []
for i, l in enumerate(ch):
    q = []
    for j, (a, c) in enumerate(l): s = T[i][0] + OFF - .04 if j == 0 else float(ws[n][1]); s = min(max(s, q[-1] + .12 if q else 0), T[i][1] + OFF - .1); n += len(a.split()); q.append(round(s, 2)); C.append([q[-1], 0, c, i])
    Q.append(q)
for j, c in enumerate(C): last = j + 1 == len(C) or C[j + 1][3] != c[3]; e = T[c[3]][1] + OFF; c[1] = round(min(C[j + 1][0] if j + 1 < len(C) else 99, e + .3 if last else 99), 2)
json.dump(dict(D=DUR, Q=Q, CAP=[c[:3] for c in C], LINES=[[round(a + OFF, 2), round(b + OFF, 2)] for a, b in T], WORDS=[[a, round(float(b), 2)] for a, b, *_ in ws]), open(W + '/timing.json', 'w'))
a, b = D.words(full), D.words(' '.join(q[0] for q in heard)); r = difflib.SequenceMatcher(None, a, b, autojunk=False); talk = len(x) / SR
print(f'{DUR} s film, {talk:.1f} s of speech, {len(a) / talk * 60:.0f} words a minute, word match {r.ratio():.3f}')
print('differences (only numbers written as digits are fine):', [(' '.join(a[i:j]), ' '.join(b[k:l])) for o, i, j, k, l in r.get_opcodes() if o != 'equal'])
if talk < 57: print('TOO SHORT: add a checked fact or two, then --redo. Do not pad with silence.')
for i, q in enumerate(Q): print(i, q, '|', L[i])
