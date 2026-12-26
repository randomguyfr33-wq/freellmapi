"""One-time planet pictures for space.py -> ~/shorts/tex/space (about a minute). All sources are public domain NASA / USGS pictures read out of packages
(nothing from them is run): Blue Marble tiles (@freetiler/nasa-bluemarble) and basemap-data's Blue Marble for the poles; clouds, city lights and water mask from
three-globe; LRO moon colour and Viking Mars colour from wakusei-planets (NOTICE.md: public domain, NASA SVS / NASA JPL USGS); Tycho sky map (NASA SVS) from spacekit.js.
Small craters and fine relief are generated here."""
import os, subprocess, sys, glob, zipfile
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
from concurrent.futures import ThreadPoolExecutor
Image.MAX_IMAGE_PIXELS = None; R = os.environ.get('SHORTS', os.path.expanduser('~/shorts')); P = R + '/data/space'; O = R + '/tex/space'; os.makedirs(P, exist_ok=True); os.makedirs(O, exist_ok=True)
def get(n, d):
    d = f'{P}/{d}'
    if not os.path.isdir(d + '/package'): os.makedirs(d, exist_ok=True); f = subprocess.run(['npm', 'pack', n, '--ignore-scripts', '--silent'], cwd=d, capture_output=True, text=True, check=True).stdout.split()[-1]; subprocess.run(['tar', 'xzf', f, '--no-same-owner'], cwd=d, check=True)
def pole():
    if not glob.glob(P + '/bm/*'): os.makedirs(P + '/bm', exist_ok=True); subprocess.run([sys.executable, '-m', 'pip', 'download', '-q', '--no-deps', '-d', P + '/whl', 'basemap-data==2.0.0'], check=True); z = zipfile.ZipFile(glob.glob(P + '/whl/*.whl')[0]); open(P + '/bm/bmng.jpg', 'wb').write(z.read('mpl_toolkits/basemap_data/bmng.jpg'))
def earth(W=8192):
    if os.path.exists(O + '/earth.jpg'): return
    T = P + '/bluemarble/package/tiles/6'; z = 64; ex = sorted(glob.glob(T + '/*/*')); s = Image.open(ex[0]).size[0]; k = 128; M = np.zeros((z * k, z * k, 3), np.uint8)
    def t(f): x, y = int(f.split('/')[-2]), int(os.path.basename(f).split('.')[0]); return x, y, np.asarray(Image.open(f).convert('RGB').resize((k, k), Image.LANCZOS))
    with ThreadPoolExecutor(4) as p:
        for x, y, a in p.map(t, ex): M[y * k:y * k + k, x * k:x * k + k] = a
    H = W // 2; lat = np.radians(90 - (np.arange(H) + .5) / H * 180); my = (1 - np.log(np.tan(np.clip(lat, -1.48, 1.48) / 2 + np.pi / 4)) / np.pi) / 2 * z * k - .5; y0 = np.clip(np.floor(my).astype(int), 0, z * k - 2); f = np.clip(my - y0, 0, 1)[:, None, None]
    a = M[y0] * (1 - f) + M[y0 + 1] * f; a = np.asarray(Image.fromarray(a.astype('uint8')).resize((W, H), Image.LANCZOS)).astype(np.float32); b = np.asarray(Image.open(P + '/bm/bmng.jpg').convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32); w = np.clip((np.degrees(np.abs(lat)) - 78) / 5, 0, 1)[:, None, None]
    Image.fromarray((a * (1 - w) + b * w).clip(0, 255).astype('uint8')).save(O + '/earth.jpg', quality=94)
    G = P + '/globe/package/example/'; c = Image.open(G + 'clouds/clouds.png').convert('RGBA').split()[3]; c.save(O + '/clouds.png'); Image.open(G + 'img/earth-water.png').convert('L').save(O + '/water.png'); Image.open(G + 'img/earth-topology.png').convert('L').save(O + '/topo.png')
    n = np.asarray(Image.open(G + 'img/earth-night.jpg').convert('RGB')).astype(np.float32); l = np.clip(n[..., 0] - .50 * n[..., 2] - 9, 0, 255); l = 255 * (np.clip(gaussian_filter(l, .8) / 150, 0, 1) ** 1.1); Image.fromarray(l.astype('uint8')).save(O + '/lights.png')
def craters(W, n, seed, rmin, rmax, dens=None, pw=1.9, rays=0):  # height and brightness of random round craters on a map of the whole ball
    rn = np.random.default_rng(seed); H = W // 2; h = np.zeros((H, W), np.float32); br = np.zeros((H, W), np.float32); u = rn.random(n); rr = (rmin ** -pw + u * (rmax ** -pw - rmin ** -pw)) ** (-1 / pw); la = np.arcsin(rn.uniform(-.995, .995, n)); lo = rn.uniform(0, 2 * np.pi, n)
    for r, a, o in sorted(zip(rr, la, lo), key=lambda q: -q[0]):
        if dens is not None and rn.random() > dens[min(H - 1, int((.5 - a / np.pi) * H)), int(o / 2 / np.pi * W) % W]: continue
        R_ = r * (2.2 if rn.random() > rays else 5); y = (.5 - a / np.pi) * H; py = R_ / np.pi * H; y0, y1 = int(max(0, y - py)), int(min(H, y + py + 1)); ca = max(.06, np.cos(a)); x = o / 2 / np.pi * W; px = min(W / 2 - 1, R_ / 2 / np.pi * W / ca); xi = np.arange(int(x - px), int(x + px + 1)); Y = np.arange(y0, y1)
        if len(Y) < 2 or len(xi) < 2: continue
        dy = (Y[:, None] + .5 - y) / H * np.pi; dx = (xi[None] + .5 - x) / W * 2 * np.pi * np.cos((.5 - (Y[:, None] + .5) / H) * np.pi); th = np.arctan2(dy, dx); d = np.sqrt(dx * dx + dy * dy) / r * (1 + .05 * np.sin(th * 3 + o * 9) + .03 * np.sin(th * 7 + o * 31)); fr = rn.uniform(.45, 1)
        q = np.where(d < 1, (d ** 2.6 - 1) * .9 + .28, .28 * np.clip(d, 1, None) ** -3.2); q = np.where(d < .22, np.maximum(q, -.62 + .42 * (1 - d / .22)), q) if r > .03 else q
        ix = np.ix_(Y, xi % W); fade = np.clip((2.2 - d) / .6, 0, 1); h[ix] += (q * fade * r * fr).astype(np.float32)
        if R_ > r * 3: ray = np.clip(np.sin(th * 9 + o * 5) * .5 + np.sin(th * 23 + o) * .35 + .25, 0, 1) * np.exp(-d / 1.7) * np.clip((5 - d) / 2, 0, 1) + .8 * np.exp(-(d / 1.1) ** 4); br[ix] += (ray * .5 * fr).astype(np.float32)
        else: br[ix] += (np.exp(-((d - .95) / .16) ** 2) * .10 * fr * (r > .004)).astype(np.float32)
    return h, br
def noise(W, seed, a, b, p=1.0):  # wrapped fractal noise between two wavelengths (pixels)
    H = W // 2; rn = np.random.default_rng(seed); fy = np.fft.fftfreq(H)[:, None]; fx = np.fft.rfftfreq(W)[None]; f = np.sqrt(fx * fx + fy * fy) + 1e-9; s = np.fft.irfft2(np.fft.rfft2(rn.standard_normal((H, W)).astype(np.float32)) * f ** -p * (f > 1 / b) * (f < 1 / a), (H, W)); return (s / s.std()).astype(np.float32)
up = lambda f, W: np.asarray(Image.open(f).convert('RGB').resize((W, W // 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(W / 5000))).astype(np.float32) / 255
def moon(W=8192):
    if os.path.exists(O + '/moon.jpg'): return
    c = up(P + '/planets/package/dist/textures/moon-1024.webp', W); l = c.mean(2); hi = np.clip((l - .36) / .16, 0, 1)
    h, b = craters(W, 60000, 3, .0015, .030, .06 + .94 * hi, 2.25, .004); n = noise(W, 1, 3, 400, 1.3)
    a = c * (1 + .10 * noise(W, 2, 2.5, 120, .8)[..., None] * (.4 + .6 * hi[..., None])) + b[..., None] * .22; Image.fromarray((a * 255).clip(0, 255).astype('uint8')).save(O + '/moon.jpg', quality=94); hh(h * 1.0 + n * .0011 * (.35 + .65 * hi), 'moon_h', 24)
def mars(W=8192):
    if os.path.exists(O + '/mars.jpg'): return
    c = up(P + '/planets/package/dist/textures/mars-1024.webp', W); y = np.linspace(0, 1, W // 2)[:, None]; m = np.clip((y - .28) / .2, 0, 1); h, b = craters(W, 16000, 8, .0016, .035, np.repeat(.15 + .85 * m, W, 1), 2.1, 0); n = noise(W, 5, 3, 500, 1.35)
    a = c * (1 + .085 * noise(W, 6, 2.5, 200, .9)[..., None]) + b[..., None] * .10; Image.fromarray((a * 255).clip(0, 255).astype('uint8')).save(O + '/mars.jpg', quality=94); hh(h * .7 + n * .0013, 'mars_h', 24)
def jupiter(W=6144):  # Cassini map (NASA / JPL / SSI, public domain) with finer swirls: the map is bent along the bands by noise at small sizes
    if os.path.exists(O + '/jupiter.jpg'): return
    from scipy.ndimage import map_coordinates
    H = W // 2; c = np.asarray(Image.open(P + '/planets/package/dist/textures/jupiter-1024.webp').convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32) / 255; y, x = np.mgrid[0:H, 0:W].astype(np.float32); a, b, e = noise(W, 21, 8, 90, 1.2), noise(W, 22, 8, 90, 1.2), noise(W, 23, 5, 40, 1.0); q = np.stack([map_coordinates(c[..., i], [y + a * .8 + e * .15, x + b * 2.6], order=1, mode="wrap") for i in range(3)], 2)
    st = gaussian_filter(np.random.default_rng(5).standard_normal((H, W)).astype(np.float32), (1.1, 11), mode='wrap'); st /= st.std(); q *= (1 + .010 * st + .022 * e)[..., None]; g = q.mean(2, keepdims=True); q = g + (q - g) * 1.35; la = np.abs(np.linspace(90, -90, H))[:, None, None]; w = np.clip((la - 62) / 18, 0, 1); q = q * (1 - w) + np.array([.47, .43, .39]) * (.9 + .25 * g) * w
    Image.fromarray((np.clip(q * 1.04, 0, 1) * 255).astype('uint8')).save(O + '/jupiter.jpg', quality=94)
def io(W=6144):  # Voyager and Galileo colour map (NASA / JPL / USGS, public domain)
    if os.path.exists(O + '/io.jpg'): return
    c = up(P + '/planets/package/dist/textures/io-1024.webp', W); g = c.mean(2); n = noise(W, 31, 3, 300, 1.25); a = c * (1 + .09 * noise(W, 32, 2.5, 120, .8)[..., None]); m = a.mean(2, keepdims=True); a = (m + (a - m) * 1.45) * np.array([1.22, 1.10, .92]); Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(O + '/io.jpg', quality=94); hh(n * .0016 + (g - gaussian_filter(g, 60)) * .012, 'io_h', 24)
def hh(h, n, k): v = np.clip(h * k * 65535 / 2 + 32768, 0, 65535).astype(np.uint16); Image.fromarray(v).save(f'{O}/{n}.png')
def sky():
    if os.path.exists(O + '/stars.jpg'): return
    a = np.asarray(Image.open(P + '/sky/package/src/assets/skybox/nasa_tycho.jpg').convert('RGB')).astype(np.float32) / 255; g = np.stack([gaussian_filter(a[..., i], 14, mode='wrap') for i in range(3)], 2); s = np.clip(a - g, 0, 1); q = g * np.array([1.05, .98, 1.02]); Image.fromarray((np.clip(q * 2.0 + s * 2.6, 0, 1) * 255).astype('uint8')).save(O + '/stars.jpg', quality=95)
if __name__ == '__main__':
    with ThreadPoolExecutor(5) as p:
        for j in [p.submit(get, 'three-globe@2.45.7', 'globe'), p.submit(get, '@freetiler/nasa-bluemarble', 'bluemarble'), p.submit(get, 'spacekit.js', 'sky'), p.submit(get, '@johnmorrisdotca/wakusei-planets@1.5.2', 'planets'), p.submit(pole)]: j.result()
    k = sys.argv[1:] or ['earth', 'moon', 'mars', 'sky', 'jupiter', 'io']; q = [subprocess.Popen([sys.executable, '-c', f'import sys;sys.path.insert(0,{os.path.dirname(os.path.abspath(__file__))!r});import spacetex as s;s.{n}()']) for n in k]; e = [x.wait() for x in q]; print('space pictures', 'FAILED' if any(e) else 'ready', O); sys.exit(any(e))
