"""render.py <film> st  "A 0.2,1.4" "B 1" ...   test frames -> ~/shorts/films/<film>/st/ and st.jpg (seconds inside the shot)
render.py <film> all [procs]                   every frame of the film, 3 shots at a time; run it again to resume
render.py <film> status                        frames done, speed, time left"""
import glob, os, subprocess, sys, time
E = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get('SHORTS', os.path.expanduser('~/shorts'))
film = os.path.basename(os.environ['FILMDIR']) if 'FILMDIR' in os.environ else sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else ''; W = f'{R}/films/{film}'; F = f'{E}/../films/{film}'
def cuts():
    import json, re
    s = open(F + '/shots.py').read(); C = eval(re.search(r'^CUTS=(.*)$', s, re.M | re.S).group(1).strip().split('\n#')[0]); D = json.load(open(W + '/timing.json'))['D']
    a = [round(t * 24) for _, t, _ in C] + [round(D * 24)]; return [(n, a[i], a[i + 1], o) for i, (n, _, o) in enumerate(C)]
def jobs():
    J = {}
    for n, a, b, o in cuts(): J.setdefault(n, set()).update(range(o, o + b - a))
    return {n: sorted(f for f in s) for n, s in J.items()}
def good(p):  # a finished PNG ends with IEND
    try:
        with open(p, 'rb') as f: f.seek(-12, 2); return b'IEND' in f.read()
    except OSError: return False
if __name__ != '__main__': pass
elif mode == 'status':
    J = jobs(); t = sum(map(len, J.values())); f = [p for p in glob.glob(W + '/fr/*.png')]; m = sorted(map(os.path.getmtime, f))[-60:]
    d = sum(good(f'{W}/fr/{n}_{i:04d}.png') for n, s in J.items() for i in s); v = (m[-1] - m[0]) / max(1, len(m) - 1) if m else 0
    print(f'{d}/{t} frames, {v:.1f} s each, about {(t - d) * v / 60:.0f} min left')
elif mode in ('one', 'still'):
    sys.path[:0] = [E, F]; import shots as M; from setup import *
    n = sys.argv[3]; clear(); up, D = M.FN[n](); S = bpy.context.scene; st = mode == 'still'; cyc(360 if st else 608, 640 if st else 1080, 6)
    S.cycles.use_adaptive_sampling = False; S.cycles.denoising_prefilter = 'FAST'; S.cycles.denoising_quality = 'BALANCED'
    if st:
        for t in sys.argv[4].split(','): up(float(t)); shot(f'{W}/st/{n}_{t}.png')
    else:
        for f in jobs()[n]:
            o = f'{W}/fr/{n}_{f:04d}.png'
            if good(o): continue
            up(f / 24 * M.SPEED); shot(o)
else:
    os.makedirs(W + '/st', exist_ok=True); os.makedirs(W + '/fr', exist_ok=True); os.makedirs(W + '/log', exist_ok=True); st = mode == 'st'
    A = [a.split() for a in sys.argv[3:]] if st else [[n] for n in jobs()]; P = 2 if st else int(sys.argv[3]) if len(sys.argv) > 3 else 3; run = []; bad = []; old = time.time()
    def reap(block):
        while [q for q in run if q[1].poll() is None] and (block or sum(q[1].poll() is None for q in run) >= P): time.sleep(.5)
        for q in [q for q in run if q[1].poll() is not None]: run.remove(q); q[1].returncode and bad.append(q[0])
    for a in A:
        reap(False); run.append((a[0], subprocess.Popen([sys.executable, __file__, film, 'still' if st else 'one', *a], stdout=open(f'{W}/log/{a[0]}.log', 'w'), stderr=subprocess.STDOUT)))
    reap(True)
    for n in bad: print('FAILED', n, open(f'{W}/log/{n}.log').read()[-700:])
    if st:
        from PIL import Image
        f = [f'{W}/st/{a[0]}_{t}.png' for a in A for t in a[1].split(',')]; f = [p for p in f if os.path.exists(p) and os.path.getmtime(p) > old]; S = Image.new('RGB', (360 * min(5, max(1, len(f))), 640 * ((len(f) + 4) // 5 or 1)))
        for i, p in enumerate(f): S.paste(Image.open(p).convert('RGB'), (i % 5 * 360, i // 5 * 640))
        S.save(W + '/st.jpg', quality=90); print([os.path.basename(p) for p in f], W + '/st.jpg')
    else: print('done' if not bad else 'NOT complete'); sys.exit(bool(bad))
