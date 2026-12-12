"""Premium before/after 1080x1350, little text.  python3 ba2.py cfg.json out.jpg"""
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', s)
W, H = 1080, 1350
C = json.load(open(sys.argv[1]))
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255)
PH = 930

def fit(path, w, h, fy):
    p = Image.open(path).convert('RGB'); s = max(w / p.width, h / p.height)
    p = p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)
    x = (p.width - w) // 2; y = int((p.height - h) * fy)
    return p.crop((x, y, x + w, y + h))

im = Image.new('RGBA', (W, H), NAVY + (255,))
b = ImageEnhance.Color(fit(C['before'], 540, PH, C.get('fy_b', .3))).enhance(0.55)
b = ImageEnhance.Brightness(b).enhance(0.9)
a = fit(C['after'], 540, PH, C.get('fy_a', .4))
im.paste(b, (0, 0)); im.paste(a, (540, 0))

# gradients: top for the headline, bottom melting into navy
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
for y in range(0, 300): gd.line([(0, y), (W, y)], fill=NAVY + (int(230 * (1 - y / 300) ** 1.4),))
for y in range(PH - 330, PH): gd.line([(0, y), (W, y)], fill=NAVY + (int(255 * ((y - PH + 330) / 330) ** 1.6),))
im.alpha_composite(g)
d = ImageDraw.Draw(im)
d.line([(540, 230), (540, PH - 120)], fill=GOLD + (200,), width=3)

def ctext(y, txt, f, fill, cx=W / 2, sp=0):
    w = d.textlength(txt, font=f) + sp * (len(txt) - 1); x = cx - w / 2
    if not sp: d.text((x, y), txt, font=f, fill=fill); return
    for ch in txt: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp

def fitf(n, s, txt, sp=0):
    f = F(n, s)
    while d.textlength(txt, font=f) + sp * len(txt) > W - 70: s -= 2; f = F(n, s)
    return f
ctext(46, C['h1'], fitf('Montserrat-900', 66, C['h1']), WHITE)
ctext(132, C['h2'], fitf('Montserrat-600', 36, C['h2'], 3), GOLD, sp=3)
# panel labels
fl = F('Montserrat-800', 30)
for cx, txt, col in ((270, C['lb'], (230, 230, 230)), (810, C['la'], GOLD)):
    tw = d.textlength(txt, font=fl) + 4 * (len(txt) - 1)
    d.rounded_rectangle((cx - tw / 2 - 24, 214, cx + tw / 2 + 24, 266), 26, outline=col, width=2, fill=(9, 20, 40, 150))
    ctext(222, txt, fl, col, cx=cx, sp=4)

# product
p = Image.open(C['product']).convert('RGBA'); ph = C.get('ph', 520); p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
if p.width > C.get('maxw', 9999): p = p.resize((C['maxw'], round(p.height * C['maxw'] / p.width)), Image.LANCZOS)
ph = p.height
px = (W - p.width) // 2; py = C.get('py', 640)
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gw = ImageDraw.Draw(glow)
gw.ellipse((px - 160, py + 60, px + p.width + 160, py + ph + 40), fill=GOLD + (70,))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((px - 20, py + ph - 40, px + p.width + 20, py + ph + 24), fill=(0, 0, 0, 160))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(p, (px, py))
d = ImageDraw.Draw(im)

# side claims
fbig = F('Montserrat-900', 50); fsm = F('Montserrat-600', 26)
for cx, big, sm in ((190, C['l1'], C['l2']), (W - 190, C['r1'], C['r2'])):
    ctext(py + ph - 210, big, fbig, GOLD, cx=cx)
    d.line([(cx - 70, py + ph - 140), (cx + 70, py + ph - 140)], fill=GOLD, width=2)
    ctext(py + ph - 122, sm, fsm, WHITE, cx=cx, sp=2)

# CTA
f = F('Montserrat-900', 38); t = C['cta']; tw = d.textlength(t, font=f) + 2 * (len(t) - 1)
y0 = H - 128
d.rounded_rectangle((W / 2 - tw / 2 - 56, y0, W / 2 + tw / 2 + 56, y0 + 82), 41, fill=GOLD)
ctext(y0 + 20, t, f, NAVY, sp=2)
im.convert('RGB').save(sys.argv[2], quality=94)
