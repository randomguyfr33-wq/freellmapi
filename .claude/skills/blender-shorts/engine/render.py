"""render.py <film> st  "A 0.2,1.4" "B 1" ...   test frames -> ~/shorts/films/<film>/st/ and st.jpg (seconds inside the shot)
render.py <film> hd "A 0.2" "B 1" ...         the same at final quality (about 25 s each) -> hd/*.png: check faces and hands up close
render.py <film> draft                         the whole film small and rough, 6 frames a second, about 10 minutes -> draft_*.jpg: look at every one
render.py <film> all [procs]                   every frame at full quality, 2 shots at a time; pauses itself after 115 minutes, run it again to carry on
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
SPP = int(os.environ.get('SPP', 3))                                     # light samples a pixel; a film can change single shots with SPP={'B':8} in shots.py
def quality(S, spp, hi=False):                        # the final look: full HD with the thorough denoiser. Measured: about 24 s a frame, 11 h a film
    from setup import cyc, bpy
    cyc(1080, 1920, spp); C = S.cycles; C.use_adaptive_sampling = False; C.sampling_pattern = 'BLUE_NOISE'; C.max_bounces = 5 if hi else 4; C.diffuse_bounces = 3 if hi else 2; C.denoising_prefilter = 'FAST'; C.denoising_quality = 'HIGH' if hi else 'BALANCED'
    keep = set()                            # sparks, stars, streaks, smoke and glows are seen but need not light the scene: sampling each as a lamp is slow
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        d = sorted(o.dimensions)
        for m in o.data.materials:
            if m and d[1] > .045 and len(o.data.polygons) < 6000 and m.name.split('.')[0] in ('g', 'pic', 'winlit', 'shade', 'lava'): keep.add(m.name)
    for m in bpy.data.materials: m.cycles.emission_sampling = 'AUTO' if m.name in keep else 'NONE'
    C.use_light_tree = sum(o.type == 'LIGHT' for o in bpy.data.objects) + sum(o.type == 'MESH' and any(m and m.name.startswith('g') for m in o.data.materials) for o in bpy.data.objects) > 12   # the light tree only pays off with many lights
if __name__ != '__main__': pass
elif mode == 'status':
    J = jobs(); t = sum(map(len, J.values())); f = [p for p in glob.glob(W + '/fr/*.png')]; m = sorted(map(os.path.getmtime, f))[-60:]
    d = sum(good(f'{W}/fr/{n}_{i:04d}.png') for n, s in J.items() for i in s); v = (m[-1] - m[0]) / max(1, len(m) - 1) if m else 0
    print(f'{d}/{t} frames, {v:.1f} s each, about {(t - d) * v / 60:.0f} min left')
elif mode in ('one', 'still', 'rough', 'hdone'):
    sys.path[:0] = [E, F]; import shots as M; from setup import *
    n = sys.argv[3]; clear(); up, D = M.FN[n](); S = bpy.context.scene
    if mode in ('one', 'hdone'): hi = n in getattr(M, 'HI', ()); quality(S, getattr(M, 'SPP', {}).get(n, 6 if hi else SPP), hi)   # HI={'D1',...} in shots.py: 6 samples and one more light bounce
    else: cyc(360, 640, 6 if mode == 'still' else 4); S.cycles.use_adaptive_sampling = False; S.cycles.denoising_prefilter = 'FAST'; S.cycles.denoising_quality = 'BALANCED'
    if mode in ('still', 'hdone'):
        for t in sys.argv[4].split(','): up(float(t)); shot(f'{W}/st/{n}_{t}.png' if mode == 'still' else f'{W}/hd/{n}_{t}.png')
    elif mode == 'rough':
        for f in jobs()[n][::4]: up(f / 24 * M.SPEED); shot(f'{W}/draft/{n}_{f:04d}.png')
    else:
        for f in jobs()[n]:
            o = f'{W}/fr/{n}_{f:04d}.png'
            if good(o): continue
            if time.time() > float(os.environ.get('UNTIL', 9e12)): sys.exit(3)
            up(f / 24 * M.SPEED); shot(o)
else:
    try: open('/proc/self/autogroup', 'w').write('-10' if mode == 'all' else '3')   # the final render goes first, tests only get what it leaves over (plain `nice` does nothing between two background commands)
    except OSError: pass
    os.makedirs(W + '/st', exist_ok=True); os.makedirs(W + '/fr', exist_ok=True); os.makedirs(W + '/log', exist_ok=True); os.makedirs(W + '/draft', exist_ok=True); os.makedirs(W + '/hd', exist_ok=True); hd = mode == 'hd'; st = mode in ('st', 'hd'); dr = mode == 'draft'; env = {**os.environ, 'UNTIL': str(time.time() + 60 * float(os.environ.get('MINUTES', 115)))}
    A = [a.split() for a in sys.argv[3:]] if st else [[n] for n in jobs()]; P = 1 if hd else 2 if st else int(sys.argv[3]) if len(sys.argv) > 3 else 3 if dr else 2; late = []; run = []; bad = []; old = time.time()
    def reap(block):
        while [q for q in run if q[1].poll() is None] and (block or sum(q[1].poll() is None for q in run) >= P): time.sleep(.5)
        for q in [q for q in run if q[1].poll() is not None]: run.remove(q); q[1].returncode and (late if q[1].returncode == 3 else bad).append(q[0])
    for a in A:
        reap(False)
        if late: break
        run.append((a[0], subprocess.Popen([sys.executable, __file__, film, 'hdone' if hd else 'still' if st else 'rough' if dr else 'one', *a], env=env, stdout=open(f'{W}/log/{a[0]}.log', 'w'), stderr=subprocess.STDOUT)))
    reap(True)
    for n in bad: print('FAILED', n, open(f'{W}/log/{n}.log').read()[-700:])
    if st:
        from PIL import Image
        f = [f'{W}/{"hd" if hd else "st"}/{a[0]}_{t}.png' for a in A for t in a[1].split(',')]; f = [p for p in f if os.path.exists(p) and os.path.getmtime(p) > old]; S = Image.new('RGB', (360 * min(5, max(1, len(f))), 640 * ((len(f) + 4) // 5 or 1)))
        for i, p in enumerate(f): S.paste(Image.open(p).convert('RGB').resize((360, 640)), (i % 5 * 360, i // 5 * 640))
        S.save(W + f'/{mode}.jpg', quality=90); print([os.path.basename(p) for p in f], W + f'/{mode}.jpg')
    elif dr:
        from PIL import Image, ImageDraw
        old = [p for p in glob.glob(W + '/draft_*.jpg')]; [os.remove(p) for p in old]; f = [(f'{W}/draft/{n}_{i:04d}.png', f'{n} {(a + i - o) / 24:.1f}s') for n, a, b, o in cuts() for i in range(o, o + b - a) if not (i - jobs()[n][0]) % 4]
        for k in range(0, len(f), 32):
            S = Image.new('RGB', (8 * 240, 4 * 427))
            for i, (p, t) in enumerate(f[k:k + 32]):
                if os.path.exists(p): q = Image.open(p).convert('RGB').resize((240, 427)); ImageDraw.Draw(q).text((5, 5), t, fill=(255, 255, 0)); S.paste(q, (i % 8 * 240, i // 8 * 427))
            S.save(f'{W}/draft_{k // 32:02d}.jpg', quality=88)
        print(len(f), 'frames,', W + '/draft_*.jpg', 'NOT complete' if bad else '')
    else: print('NOT complete: look at the errors' if bad else 'paused, run it again to carry on' if late else 'done'); sys.exit(bool(bad))
