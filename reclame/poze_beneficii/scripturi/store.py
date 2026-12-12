"""Animated 'TOP 1 + eMAG / Trendyol' photo-video.  python3 store.py cfg.json out_basename"""
import sys, json, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', s)
C = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1350, 30; DUR = 9.0; N = int(DUR * FPS)
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255)

bg = Image.open(C['bg']).convert('RGB'); s = max(W / bg.width, H / bg.height) * 1.06
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
for y in range(0, 470): od.line([(0, y), (W, y)], fill=NAVY + (int(C.get('top_a', 235) * (1 - y / 470) ** 1.1),))
for y in range(H - 470, H): od.line([(0, y), (W, y)], fill=NAVY + (int(250 * ((y - H + 470) / 470) ** 1.4),))

prods = []
for path, ph in C['products']:
    p = Image.open(path).convert('RGBA'); p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
    if p.width > ph * 1.2: p = p.resize((round(ph * 1.2), round(p.height * ph * 1.2 / p.width)), Image.LANCZOS)
    prods.append(p)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back(t):  # overshoot pop
    t = max(0, min(1, t)); c = 1.7; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def tl(d, t, f, sp=0): return d.textlength(t, font=f) + sp * (len(t) - 1)
def ctext(d, y, t, f, fill, cx=W / 2, sp=0):
    x = cx - tl(d, t, f, sp) / 2
    if not sp: d.text((x, y), t, font=f, fill=fill); return
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp

fsm = F('Montserrat-800', 30); fbig = F('Montserrat-900', 150); fh = F('Montserrat-900', 50); fh2 = F('Montserrat-600', 30)
fpill = F('Montserrat-900', 46); fpl = F('Montserrat-600', 24); fc = F('Montserrat-900', 36); ft = F('Montserrat-600', 25)

def medal(cx, cy, r, a, rot):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(16):  # sun rays
        ang = rot + k * math.pi / 8; r2 = r * 1.55
        pts = [(cx + r * .9 * math.cos(ang - .09), cy + r * .9 * math.sin(ang - .09)), (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)),
               (cx + r * .9 * math.cos(ang + .09), cy + r * .9 * math.sin(ang + .09))]
        d.polygon(pts, fill=GOLD + (int(70 * a / 255),))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD + (a,))
    d.ellipse((cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10), outline=NAVY + (a,), width=4)
    t = 'TOP'; ctext(d, cy - r * .62, t, F('Montserrat-900', int(r * .34)), NAVY + (a,), cx=cx, sp=4)
    ctext(d, cy - r * .36, '1', F('Montserrat-900', int(r * 1.0)), NAVY + (a,), cx=cx)
    return lay

def pill(d_im, x, y, name, sub, e):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * e)
    w = max(tl(d, name, fpill), tl(d, sub, fpl, 2)) + 80; h = 112
    d.rounded_rectangle((x, y, x + w, y + h), 24, fill=WHITE + (int(245 * e),), outline=GOLD + (a,), width=4)
    d.text((x + 40, y + 12), name, font=fpill, fill=NAVY + (a,))
    xx = x + 40
    for ch in sub: d.text((xx, y + 72), ch, font=fpl, fill=(150, 112, 40, a)); xx += d.textlength(ch, font=fpl) + 2
    d_im.alpha_composite(lay); return w

def frame(i):
    t = i / FPS; z = 1 + 0.04 * t / DUR
    bw, bh = round(bg.width * z), round(bg.height * z); b = bg.resize((bw, bh), Image.BILINEAR)
    ox = (bw - W) // 2 + C.get('bgx', 0); oy = (bh - H) // 2 + C.get('bgy', 0)
    im = b.crop((ox, oy, ox + W, oy + H)).convert('RGBA'); im.alpha_composite(ov); d = ImageDraw.Draw(im)
    # 1) medal pops
    e = back((t - 0.1) / 0.6)
    if e > 0:
        r = int(C.get('mr', 110) * e); mx, my = C.get('mx', 170), C.get('my', 180)
        im.alpha_composite(medal(mx, my, max(r, 1), int(255 * min(1, e)), t * 0.25)); d = ImageDraw.Draw(im)
    # 2) headline
    a = int(255 * ease((t - 0.5) / 0.5)); hx = C.get('hx', 640)
    for k, line in enumerate(C['h1']):
        sz = 50 if k == 0 else 64; f = F('Montserrat-900', sz)
        while tl(d, line, f) > C.get('hw', 820): sz -= 2; f = F('Montserrat-900', sz)
        ctext(d, 70 + k * 62 + (k > 0) * 4, line, f, (WHITE if k != 1 else GOLD) + (a,), cx=hx)
    a = int(255 * ease((t - 1.0) / 0.5)); ctext(d, C.get('h2y', 228), C['h2'], fh2, WHITE + (a,), cx=hx, sp=2)
    # 3) products rise
    pa = ease((t - 1.1) / 0.9)
    tot = sum(p.width for p in prods) + C.get('gap', -30) * (len(prods) - 1); x = C.get('px', (W - tot) // 2)
    base = C.get('pbase', 1020)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.ellipse((x - 80, base - 360, x + tot + 80, base + 40), fill=GOLD + (int(70 * pa),))
    gd.ellipse((x, base - 30, x + tot, base + 26), fill=(0, 0, 0, int(160 * pa)))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(34)))
    order = sorted(range(len(prods)), key=lambda k: -abs(k - (len(prods) - 1) / 2))
    xs = []; xx = x
    for p in prods: xs.append(xx); xx += p.width + C.get('gap', -30)
    for k in order:
        p = prods[k]; dl = abs(k - (len(prods) - 1) / 2) * 0.12
        pk = ease((t - 1.1 - dl) / 0.8)
        if pk <= 0: continue
        yy = base - p.height + int((1 - pk) * 500) + int(4 * math.sin(t * 2 + k))
        im.alpha_composite(p, (xs[k], yy))
    d = ImageDraw.Draw(im)
    # 4) marketplace badges slide in
    for k, (name, sub) in enumerate(C['shops']):
        e = ease((t - (2.4 + k * 0.6)) / 0.45)
        if e <= 0: continue
        bx, by = C['shop_pos'][k]; dx = int((1 - e) * (-260 if bx < W / 2 else 260))
        pill(im, bx + dx, by, name, sub, e)
    d = ImageDraw.Draw(im)
    # 5) trust + pulsing CTA
    e = ease((t - 4.0) / 0.5)
    if e > 0:
        aa = int(255 * e)
        if C.get('trust'): ctext(d, C.get('ty', H - 200), C['trust'], ft, GOLD + (aa,), sp=3)
        cy = C.get('cta_y', H - 100)
        pul = 1 + 0.035 * math.sin(t * 6) * (e >= 1)
        tw = tl(d, C['cta'], fc, 2); bw2, bh2 = (tw + 100) * pul, 80 * pul
        d.rounded_rectangle((W / 2 - bw2 / 2, cy - bh2 / 2, W / 2 + bw2 / 2, cy + bh2 / 2), 40, fill=GOLD + (aa,))
        ctext(d, cy - 21, C['cta'], fc, NAVY + (aa,), sp=2)
    d.rectangle((0, H - 6, int(W * t / DUR), H), fill=GOLD + (200,))
    return im.convert('RGB')

FR = OUT + '_fr'; os.makedirs(FR, exist_ok=True)
for i in range(N): frame(i).save(f'{FR}/{i:04d}.jpg', quality=92)
subprocess.run(f'ffmpeg -v error -y -framerate {FPS} -i {FR}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart {OUT}.mp4', shell=True, check=True)
frame(N - 1).save(f'{OUT}.jpg', quality=94); subprocess.run(['rm', '-rf', FR])
