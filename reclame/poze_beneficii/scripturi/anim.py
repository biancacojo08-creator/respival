"""Premium animated 'photo-video': benefits appear one by one.  python3 anim.py cfg.json out_basename"""
import sys, json, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', s)
C = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1350, 30; DUR = C.get('dur', 8.0); N = int(DUR * FPS)
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255)

bg = Image.open(C['bg']).convert('RGB'); s = max(W / bg.width, H / bg.height) * 1.06
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
for y in range(0, 330): od.line([(0, y), (W, y)], fill=NAVY + (int(235 * (1 - y / 330) ** 1.3),))
for y in range(H - 520, H): od.line([(0, y), (W, y)], fill=NAVY + (int(250 * ((y - H + 520) / 520) ** 1.5),))
prod = Image.open(C['product']).convert('RGBA'); ph = C.get('ph', 560); prod = prod.resize((round(prod.width * ph / prod.height), ph), Image.LANCZOS)
if prod.width > C.get('maxw', 9999): prod = prod.resize((C['maxw'], round(prod.height * C['maxw'] / prod.width)), Image.LANCZOS)
ph = prod.height
fh1 = F('Montserrat-900', 64)
_d = ImageDraw.Draw(Image.new('RGB', (1, 1))); _s = 64
while _d.textlength(C['h1'], font=fh1) > W - 70: _s -= 2; fh1 = F('Montserrat-900', _s)
fh2 = F('Montserrat-600', 34); _s = 34
while _d.textlength(C['h2'], font=fh2) + 3 * len(C['h2']) > W - 70: _s -= 2; fh2 = F('Montserrat-600', _s)
fb = F('Montserrat-800', 36); fc = F('Montserrat-900', 38); fs = F('Montserrat-600', 25)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def ctext(d, y, txt, f, fill, cx=W / 2, sp=0):
    w = d.textlength(txt, font=f) + sp * (len(txt) - 1); x = cx - w / 2
    for ch in (txt if sp else [txt]): d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
def check(d, x, y, r, a):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), outline=GOLD + (a,), width=3)
    d.line([(x + r * .55, y + r * 1.05), (x + r * .88, y + r * 1.38), (x + r * 1.48, y + r * .65)], fill=GOLD + (a,), width=4, joint='curve')

def frame(i):
    t = i / FPS; z = 1 + 0.035 * t / DUR
    bw, bh = round(bg.width * z), round(bg.height * z); b = bg.resize((bw, bh), Image.BILINEAR)
    ox = (bw - W) // 2 + C.get('bgx', 0); oy = (bh - H) // 2 + C.get('bgy', 0)
    im = b.crop((ox, oy, ox + W, oy + H)).convert('RGBA'); im.alpha_composite(ov); d = ImageDraw.Draw(im)
    a = int(255 * ease(t / 0.5)); ctext(d, 44, C['h1'], fh1, WHITE + (a,))
    a = int(255 * ease((t - 0.5) / 0.5)); ctext(d, 128, C['h2'], fh2, GOLD + (a,), sp=3)
    # product rises in and floats
    pa = ease((t - 0.8) / 0.8); px = C.get('px', W - prod.width - 60)
    py = C.get('py', H - ph - 170) + int((1 - pa) * 420) + int(5 * math.sin(t * 2.2))
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.ellipse((px - 120, py + 80, px + prod.width + 120, py + ph + 30), fill=GOLD + (int(60 * pa),))
    gd.ellipse((px - 10, py + ph - 34, px + prod.width + 10, py + ph + 20), fill=(0, 0, 0, int(150 * pa)))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30))); im.alpha_composite(prod, (px, py)); d = ImageDraw.Draw(im)
    # benefits one by one
    by = C.get('by', 700)
    for k, txt in enumerate(C['ben']):
        e = ease((t - (1.7 + k * 0.8)) / 0.4)
        if e <= 0: continue
        x = 44 - int((1 - e) * 80); y = by + k * 96; aa = int(255 * e)
        tw = d.textlength(txt, font=fb)
        card = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((x, y, x + tw + 100, y + 76), 38, fill=NAVY + (int(190 * e),), outline=GOLD + (int(150 * e),), width=2)
        im.alpha_composite(card); d = ImageDraw.Draw(im)
        check(d, x + 16, y + 16, 22, aa); d.text((x + 74, y + 15), txt, font=fb, fill=WHITE + (aa,))
    # trust line + CTA
    e = ease((t - (1.7 + len(C['ben']) * 0.8 + 0.2)) / 0.4)
    if e > 0:
        aa = int(255 * e); ctext(d, H - 200, C['trust'], fs, GOLD + (aa,), sp=3)
        pul = 1 + 0.035 * math.sin(t * 6) * (e >= 1)
        tw = d.textlength(C['cta'], font=fc) + 2 * (len(C['cta']) - 1); bw2, bh2 = (tw + 110) * pul, 82 * pul
        d.rounded_rectangle((W / 2 - bw2 / 2, H - 140 - bh2 / 2 + 41, W / 2 + bw2 / 2, H - 140 + bh2 / 2 + 41), 41, fill=GOLD + (aa,))
        ctext(d, H - 120, C['cta'], fc, NAVY + (aa,), sp=2)
    d.rectangle((0, H - 6, int(W * t / DUR), H), fill=GOLD + (200,))
    return im.convert('RGB')

FR = OUT + '_fr'; os.makedirs(FR, exist_ok=True)
for i in range(N): frame(i).save(f'{FR}/{i:04d}.jpg', quality=92)
subprocess.run(f'ffmpeg -v error -y -framerate {FPS} -i {FR}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart {OUT}.mp4', shell=True, check=True)
im = frame(N - 1); d = ImageDraw.Draw(im); im.save(f'{OUT}.jpg', quality=94)
subprocess.run(['rm', '-rf', FR])
