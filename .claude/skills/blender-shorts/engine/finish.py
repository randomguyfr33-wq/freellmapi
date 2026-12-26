"""finish.py <film> : mix.py + rendered frames + captions -> ~/shorts/films/<film>/<film>.mp4 (1080x1920, 24 fps, -14 LUFS)"""
import json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
E = os.path.dirname(os.path.abspath(__file__)); film = sys.argv[1]; R = os.environ.get('SHORTS', os.path.expanduser('~/shorts')); W = f'{R}/films/{film}'; F = f'{E}/../films/{film}'
from render import cuts, good
J = json.load(open(W + '/timing.json')); C = J['CAP']; SH = cuts(); w, h = 1080, 1920; FT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 66)
yy, xx = np.mgrid[0:h, 0:w]; vg = (1 - .26 * np.clip(((xx / w - .5) ** 2 * 2.2 + (yy / h - .5) ** 2 * 1.5), 0, 1))[..., None].astype(np.float32)
def fit(s): L = FT.getlength(s); return FT if L <= 960 else FT.font_variant(size=int(66 * 958 / L))   # a caption a little too wide is drawn a little smaller
def cap(t):
    s = next((c[2] for c in C if c[0] <= t < c[1]), ''); im = Image.new('RGBA', (w, h))
    if s:
        k = Image.new('L', (w, h)); ImageDraw.Draw(k).text((w / 2, 1500), s, font=fit(s), fill=255, anchor='mm', stroke_width=5); b = k.filter(ImageFilter.GaussianBlur(7)); im = Image.composite(Image.new('RGBA', (w, h), (0, 0, 0, 205)), im, b.point(lambda v: min(255, v * 2))); ImageDraw.Draw(im).text((w / 2, 1500), s, font=fit(s), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(12, 12, 14, 235))
    return im
def go(i):
    n, a, _, o = next(s for s in SH if s[1] <= i < s[2]); im = Image.open(f'{W}/fr/{n}_{i - a + o:04d}.png').convert('RGB').resize((w, h), Image.LANCZOS); x = np.asarray(im).astype(np.float32) * vg; rn = np.random.default_rng(i)
    g = np.asarray(Image.fromarray((rn.random((h // 2, w // 2)) * 255).astype('uint8')).resize((w, h), 2)).astype(np.float32) / 255 - .5; im = Image.fromarray((x + g[..., None] * 5).clip(0, 255).astype('uint8')); c = cap(i / 24 + .02); im.paste(c, (0, 0), c); im.save(f'{W}/out/f{i:04d}.jpg', quality=95, subsampling=0)
if __name__ == '__main__':
    miss = [f'{n}_{i:04d}' for n, a, b, o in SH for i in range(o, o + b - a) if not good(f'{W}/fr/{n}_{i:04d}.png')]
    if miss: sys.exit(f'{len(miss)} frames missing or broken: {miss[:8]}')
    long = [c[2] for c in C if FT.getlength(c[2]) > 1020]
    if long: sys.exit(f'captions too wide, split them: {long}')
    os.makedirs(W + '/out', exist_ok=True); subprocess.run([sys.executable, F + '/mix.py'], env={**os.environ, 'FILMDIR': W, 'PYTHONPATH': E}, check=True)
    with ProcessPoolExecutor(4) as p: list(p.map(go, range(SH[-1][2]), chunksize=8))
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', W + '/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; M = json.loads(re.search(r'\{[^{}]*\}\s*$', e).group(0))
    ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={M['input_i']}:measured_TP={M['input_tp']}:measured_LRA={M['input_lra']}:measured_thresh={M['input_thresh']}:offset={M['target_offset']}:linear=true,aresample=48000"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '24', '-i', W + '/out/f%04d.jpg', '-i', W + '/mix.wav', '-map', '0:v', '-map', '1:a', '-frames:v', str(SH[-1][2]), '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-maxrate', f'{int(92e6 * 8 / J["D"]) - 200000}', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-af', ln, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{W}/{film}.mp4'], check=True); print(f'{W}/{film}.mp4')
