"""Soft smoke, dust, steam and spray pictures, computed from 3D noise with light from above -> ~/shorts/tex/smoke0..7.png (grey = light, alpha = thickness)"""
import os, numpy as np
from scipy.ndimage import zoom, map_coordinates
from PIL import Image
T = os.path.expanduser(os.environ.get('SHORTS', '~/shorts')) + '/tex/'; N = 176
z, y, x = np.mgrid[-1:1:N*1j, -1:1:N*1j, -1:1:N*1j].astype(np.float32)          # z up, y depth, x right
for k in range(8):
    r = np.random.default_rng(k + 3); n = np.zeros((N, N, N), np.float32); a = 1
    for m in (4, 8, 16, 32, 64): n += a * zoom(r.random((m, m, m)).astype(np.float32), N / m, order=1 if m > 32 else 3)[:N, :N, :N]; a *= .56
    n = (n - n.mean()) / n.std(); w = zoom(r.random((5, 5, 5)).astype(np.float32), N / 5, order=3)[:N, :N, :N]; w = (w - w.mean()) / w.std()
    R = np.sqrt((x * 1.0) ** 2 + y ** 2 + (z * 1.12) ** 2); wispy = k >= 5
    d = np.clip((.62 if not wispy else .55) - R + .17 * n + .10 * w, 0, None) * (9 if not wispy else 3.4) * np.clip((.97 - R) * 6, 0, 1)
    ds = 2 / N; L = np.cumsum(d[::-1], 0)[::-1] * ds; L2 = np.cumsum(d, 2) * ds; li = .72 * np.exp(-1.9 * L) + .28 * np.exp(-1.6 * L2)          # light from above and from the left
    tau = np.cumsum(d, 1) * ds * 4.2; tr = np.exp(-tau); al = d * ds * 4.2; q = (li * tr * al).sum(1); A = 1 - tr[:, -1]; lum = q / np.maximum((tr * al).sum(1), 1e-4)
    lum = np.clip((lum - .05) / .80, 0, 1) ** .8; im = np.stack([lum, A], -1)[::-1]; I = Image.fromarray((np.dstack([im[..., 0]] * 3 + [im[..., 1]]) * 255).astype('uint8'), 'RGBA').resize((640, 640), 3); I.save(T + f'smoke{k}.png')
