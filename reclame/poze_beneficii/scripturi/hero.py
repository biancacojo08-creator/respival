"""Premium static heroes 1080x1350.  python3 hero.py cfg.json out.jpg
mode 'ing': ingredients background, headline, big product, 3 gold-check benefits.
mode 'big': context scene, huge two-line promise, big product on the surface."""
import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', s)
W, H = 1080, 1350
C = json.load(open(sys.argv[1]))
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255)

bg = Image.open(C['bg']).convert('RGB'); s = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
x = (bg.width - W) // 2; y = int((bg.height - H) * C.get('fy', .5))
im = bg.crop((x, y, x + W, y + H)).convert('RGBA')
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
top = 560 if C['mode'] == 'big' else 300
for yy in range(top): gd.line([(0, yy), (W, yy)], fill=NAVY + (int(250 * min(1, 1.5 * (1 - yy / top)) ** (0.9 if C['mode'] == 'big' else 1.2)),))
bot = 360 if C['mode'] == 'big' else 560
for yy in range(H - bot, H): gd.line([(0, yy), (W, yy)], fill=NAVY + (int(250 * ((yy - H + bot) / bot) ** 1.4),))
im.alpha_composite(g); d = ImageDraw.Draw(im)

def tl(t, f, sp=0): return d.textlength(t, font=f) + sp * (len(t) - 1)
def fitf(n, s, t, sp=0, mw=W - 80):
    f = F(n, s)
    while tl(t, f, sp) > mw: s -= 2; f = F(n, s)
    return f
def ctext(y, t, f, fill, cx=W / 2, sp=0):
    x = cx - tl(t, f, sp) / 2
    if not sp: d.text((x, y), t, font=f, fill=fill); return
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
def check(x, y, r):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), fill=GOLD)
    d.line([(x + r * .55, y + r * 1.05), (x + r * .88, y + r * 1.38), (x + r * 1.48, y + r * .65)], fill=NAVY, width=5, joint='curve')

p = Image.open(C['product']).convert('RGBA'); ph = C['ph']
p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
if p.width > C.get('maxw', 9999): p = p.resize((C['maxw'], round(p.height * C['maxw'] / p.width)), Image.LANCZOS)
ph = p.height; px = C.get('px', (W - p.width) // 2); py = C['py']

if C['mode'] == 'big':
    l1, l2 = C['big']
    ctext(50, l1, fitf('Montserrat-900', 118, l1), WHITE)
    ctext(182, l2, fitf('Montserrat-900', 84, l2), GOLD)
    d.line([(W / 2 - 60, 296), (W / 2 + 60, 296)], fill=GOLD, width=3)
    ctext(318, C['sub'], fitf('Montserrat-600', 32, C['sub'], 3), WHITE, sp=3)
else:
    ctext(48, C['h1'], fitf('Montserrat-900', 64, C['h1']), WHITE)
    ctext(134, C['h2'], fitf('Montserrat-600', 34, C['h2'], 3), GOLD, sp=3)

glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gw = ImageDraw.Draw(glow)
gw.ellipse((px - 170, py + 40, px + p.width + 170, py + ph + 40), fill=GOLD + (C.get('glow', 80),))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((px - 20, py + ph - 40, px + p.width + 20, py + ph + 26), fill=(0, 0, 0, 170))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); im.alpha_composite(p, (px, py)); d = ImageDraw.Draw(im)

if C['mode'] == 'ing':
    fb = F('Montserrat-800', 38); by = C.get('by', 880)
    wmax = max(tl(t, fb) for t in C['ben']) + 70; x0 = (W - wmax) / 2
    pn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((x0 - 40, by - 28, x0 + wmax + 40, by + 3 * 70 + 8), 30, fill=NAVY + (205,), outline=GOLD + (120,), width=2)
    im.alpha_composite(pn); d = ImageDraw.Draw(im)
    for k, t in enumerate(C['ben']):
        yy = by + k * 70; check(x0, yy + 2, 22); d.text((x0 + 66, yy), t, font=fb, fill=WHITE)

ctext(H - 196, C['trust'], F('Montserrat-600', 25), GOLD, sp=3)
f = F('Montserrat-900', 38); t = C['cta']; tw = tl(t, f, 2); y0 = H - 140
d.rounded_rectangle((W / 2 - tw / 2 - 56, y0, W / 2 + tw / 2 + 56, y0 + 82), 41, fill=GOLD)
ctext(y0 + 20, t, f, NAVY, sp=2)
im.convert('RGB').save(sys.argv[2], quality=94)
