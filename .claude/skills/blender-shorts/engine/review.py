"""review.py <film> 1|2|3 : evidence for the three separate reviews. The script measures; you still have to LOOK at every sheet it writes.
1 picture  sheets of every shot (4 frames a second) + sudden changes inside a shot      -> rev/p1_*.jpg
2 sound    every word heard in the finished file against the script, caption timing, loudness, gaps
3 file     the finished mp4: size, length, black or frozen parts, one frame a second    -> rev/p3_*.jpg"""
import difflib, glob, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
E = os.path.dirname(os.path.abspath(__file__)); film, k = sys.argv[1:3]; R = os.environ.get('SHORTS', os.path.expanduser('~/shorts')); W = f'{R}/films/{film}'; V = f'{W}/{film}.mp4'; J = json.load(open(W + '/timing.json')); os.makedirs(W + '/rev', exist_ok=True)
from render import cuts
def sheets(im, tag, col=6, row=3, w=300):
    h = w * 16 // 9
    for p in range(0, len(im), col * row):
        S = Image.new('RGB', (col * w, row * h))
        for j, (a, t) in enumerate(im[p:p + col * row]): a = Image.open(a).convert('RGB').resize((w, h)); ImageDraw.Draw(a).text((6, 6), t, fill=(255, 255, 0)); S.paste(a, (j % col * w, j // col * h))
        q = f'{W}/rev/{tag}_{p // (col * row)}.jpg'; S.save(q, quality=88); print(q)
run = lambda *a: subprocess.run(a, capture_output=True, text=True)
if k == '1':
    for n, a, b, o in cuts():
        g = [np.asarray(Image.open(f'{W}/fr/{n}_{i:04d}.png').convert('L').resize((76, 135))).astype(float) for i in range(o, o + b - a)]; d = np.array([abs(y - x).mean() for x, y in zip(g, g[1:])])
        if len(d) > 4:
            med = np.array([np.median(d[max(0, i - 4):i + 5]) for i in range(len(d))]); j = np.where((d > 3 * med + 2))[0]
            if len(j): print(f'look: {n} jumps at film frames {[int(a + 1 + i) for i in j]}')
    sheets([(f'{W}/out/f{i:04d}.jpg', f'{n} {i / 24:.2f}s') for n, a, b, o in cuts() for i in range(a, b, 6)], 'p1')
elif k == '2':
    sys.path[:0] = [E + '/../../../kit', E + '/../../documentary-voice']; import words as K, documentary as D
    g = {}; exec(open(f'{E}/../films/{film}/script.py').read(), g); full = ' '.join(q.split('~')[0].strip() for l in g['L'] for q in l.split('|')); H = K.recognise(K.load(V)); a, b = D.words(full), D.words(' '.join(w for w, _ in H)); r = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('word match', round(r.ratio(), 3), 'differences:', [(' '.join(a[i:j]), ' '.join(b[x:y])) for o, i, j, x, y in r.get_opcodes() if o != 'equal'])
    w = K.follow_script(H, full); n = 0; off = []
    for i, l in enumerate(g['L']):
        for q in l.split('|'): t = float(w[n][1]); c = J['CAP'][len(off)]; off.append(c[0] - t); print(f"{c[0]:6.2f}-{c[1]:6.2f}  {c[2]:32s} heard {t:6.2f}  {'LATE/EARLY' if abs(off[-1]) > .3 else ''}"); n += len(q.split('~')[0].split())
    e = run('ffmpeg', '-hide_banner', '-i', V, '-af', 'ebur128=peak=true,silencedetect=n=-45dB:d=0.6', '-f', 'null', '-').stderr; print(re.findall(r'I:\s+-?[\d.]+ LUFS', e)[-1], re.findall(r'Peak:\s+-?[\d.]+ dBFS', e)[-1], 'silences', re.findall(r'silence_start: [\d.]+', e))
else:
    print(run('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration:format=duration,size', '-of', 'compact', V).stdout); d = float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', V).stdout); print('LENGTH', d, 'OK' if 60 < d < 90 else 'FAIL: must be over 60 s')
    print('black/frozen:', re.findall(r'(?:black_start|freeze_start): ?[\d.]+', run('ffmpeg', '-hide_banner', '-i', V, '-vf', 'blackdetect=d=0.08:pix_th=0.05,freezedetect=n=-62dB:d=0.7', '-an', '-f', 'null', '-').stderr) or 'none')
    for p in glob.glob(W + '/rev/s_*.jpg'): os.remove(p)
    run('ffmpeg', '-y', '-i', V, '-vf', 'fps=1,scale=300:-1', W + '/rev/s_%03d.jpg'); sheets([(p, f'{i}.5s') for i, p in enumerate(sorted(glob.glob(W + '/rev/s_*.jpg')))], 'p3', 8, 3)
