"""Animated ads for the '3 la 139 lei' offer.  python3 offer.py cfg.json out_basename
modes: slots (products drop on 3 pedestals; optional cycle of triplets), gift, calc, ugc, compare."""
import sys, json, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', int(s))
C = json.load(open(sys.argv[1])); OUT = sys.argv[2]; M = C['mode']
W, H, FPS = 1080, 1350, 30; DUR = C.get('dur', 9.0); N = int(DUR * FPS)
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255); GREY = (170, 175, 185)
CUT = '../xmas/cut2/'

# ---------- background ----------
bg = Image.open(C['bg']).convert('RGB'); s = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
x0 = (bg.width - W) // 2; y0 = (bg.height - H) // 2
bg = bg.crop((x0, y0, x0 + W, y0 + H))
if C.get('dim'): bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(C.get('blur', 0)))).enhance(C['dim'])
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
TOP = C.get('top', 420)
for y in range(TOP): od.line([(0, y), (W, y)], fill=NAVY + (int(C.get('top_a', 235) * min(1, 1.4 * (1 - y / TOP)) ** 1.0),))
BOT = C.get('bot', 300)
for y in range(H - BOT, H): od.line([(0, y), (W, y)], fill=NAVY + (int(240 * ((y - H + BOT) / BOT) ** 1.5),))
bg = bg.convert('RGBA'); bg.alpha_composite(ov)

_pc = {}
def prod(name, ph, maxw=None):
    k = (name, ph, maxw)
    if k not in _pc:
        p = Image.open(CUT + name + '.png').convert('RGBA'); p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
        mw = maxw or int(ph * 1.15)
        if p.width > mw: p = p.resize((mw, round(p.height * mw / p.width)), Image.LANCZOS)
        _pc[k] = p
    return _pc[k]

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back(t):
    t = max(0, min(1, t)); c = 1.9; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def bounce(t):  # drop with a little bounce
    t = max(0, min(1, t))
    if t < .7: return (t / .7) ** 2
    u = (t - .7) / .3; return 1 - 0.08 * math.sin(u * math.pi)
def tl(d, t, f, sp=0): return d.textlength(t, font=f) + sp * max(0, len(t) - 1)
def fit(d, t, name, size, mw, sp=0):
    f = F(name, size)
    while tl(d, t, f, sp) > mw: size -= 2; f = F(name, size)
    return f
def ctext(d, y, t, f, fill, cx=W / 2, sp=0):
    x = cx - tl(d, t, f, sp) / 2
    if not sp: d.text((x, y), t, font=f, fill=fill); return
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp

def put_prod(im, p, cx, base, a=1.0, shadow=True, grey=False):
    if grey:
        p = ImageEnhance.Color(p).enhance(0.15); p = ImageEnhance.Brightness(p).enhance(0.75)
    if a < 1:
        p = p.copy(); al = p.getchannel('A').point(lambda v: int(v * a)); p.putalpha(al)
    x = int(cx - p.width / 2); y = int(base - p.height)
    if shadow:
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((x - 10, base - 22, x + p.width + 10, base + 14), fill=(0, 0, 0, int(150 * a)))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(p, (x, y))

def glow(im, cx, cy, rx, ry, a):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=GOLD + (int(a),))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))

def stamp(im, cx, cy, r, e, rot=-8, top='3 LA', mid='139', bot='LEI'):
    if e <= 0: return
    R = int(r * 1.5); lay = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = 28
    pts = [(R + (r * (1 if k % 2 == 0 else .9)) * math.cos(k * math.pi / n), R + (r * (1 if k % 2 == 0 else .9)) * math.sin(k * math.pi / n)) for k in range(2 * n)]
    d.polygon(pts, fill=GOLD)
    d.ellipse((R - r * .8, R - r * .8, R + r * .8, R + r * .8), outline=NAVY, width=4)
    ctext(d, R - r * .62, top, F('Montserrat-900', r * .26), NAVY, cx=R, sp=3)
    ctext(d, R - r * .38, mid, F('Montserrat-900', r * .62), NAVY, cx=R)
    ctext(d, R + r * .3, bot, F('Montserrat-900', r * .26), NAVY, cx=R, sp=4)
    sc = max(0.01, back(e)); sz = max(2, int(2 * R * sc))
    lay = lay.rotate(rot * (2 - min(1, e * 1.3)), resample=Image.BICUBIC).resize((sz, sz), Image.LANCZOS)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((cx - r * sc, cy - r * sc + 14, cx + r * sc, cy + r * sc + 14), fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(lay, (int(cx - sz / 2), int(cy - sz / 2)))

def truck(d, x, y, s, col):
    d.rounded_rectangle((x, y, x + s * 1.25, y + s * .8), 4, fill=col)
    d.polygon([(x + s * 1.3, y + s * .25), (x + s * 1.65, y + s * .25), (x + s * 1.85, y + s * .5), (x + s * 1.85, y + s * .8), (x + s * 1.3, y + s * .8)], fill=col)
    for cx in (x + s * .35, x + s * 1.55): d.ellipse((cx - s * .17, y + s * .72, cx + s * .17, y + s * 1.06), fill=col, outline=WHITE, width=2)

def ship_pill(im, cx, y, e, scale=1.0):
    if e <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * e)
    f = F('Montserrat-900', 34 * scale); t = 'TRANSPORT GRATUIT'; tw = tl(d, t, f, 2); iw = 62 * scale
    w = tw + iw + 70 * scale; h = 74 * scale; x = cx - w / 2 + (1 - e) * 120
    d.rounded_rectangle((x, y, x + w, y + h), h / 2, fill=WHITE + (a,), outline=GOLD + (a,), width=3)
    truck(d, x + 30 * scale, y + h / 2 - 20 * scale, 32 * scale, NAVY + (a,))
    xx = x + 30 * scale + iw + 10 * scale
    for ch in t: d.text((xx, y + h / 2 - 22 * scale), ch, font=f, fill=NAVY + (a,)); xx += d.textlength(ch, font=f) + 2
    im.alpha_composite(lay)

def price_line(im, y, e, cx=None, size=40):
    cx = cx if cx is not None else C.get('price_x', W / 2)
    if e <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * e)
    f1 = F('Montserrat-900', size); f2 = F('Montserrat-600', size * .72)
    t1 = 'DOAR 46 LEI / BUCATĂ'; t2 = 'în loc de 54–67 lei'
    w = tl(d, t1, f1) + 30 + tl(d, t2, f2); x = cx - w / 2
    if C.get('price_bg'): d.rounded_rectangle((x - 34, y - 14, x + w + 34, y + size + 20), (size + 34) / 2, fill=NAVY + (int(225 * e),))
    d.text((x, y), t1, font=f1, fill=WHITE + (a,)); x2 = x + tl(d, t1, f1) + 30
    d.text((x2, y + size * .2), t2, font=f2, fill=GREY + (a,))
    sx = x2 + tl(d, 'în loc de ', f2); ex = x2 + tl(d, t2, f2)
    k = ease((e - .5) / .5)
    if k > 0: d.line([(sx - 4, y + size * .62), (sx - 4 + (ex - sx + 8) * k, y + size * .5)], fill=(230, 70, 70, a), width=4)
    im.alpha_composite(lay)

def cta(im, t, y=H - 76, label='COMANDĂ ACUM'):
    e = ease((t - C.get('cta_t', 4.6)) / .4)
    if e <= 0: return
    d = ImageDraw.Draw(im); a = int(255 * e); f = F('Montserrat-900', 38)
    pul = 1 + 0.035 * math.sin(t * 6) * (e >= 1); tw = tl(d, label, f, 2); bw, bh = (tw + 110) * pul, 82 * pul
    d.rounded_rectangle((W / 2 - bw / 2, y - bh / 2, W / 2 + bw / 2, y + bh / 2), bh / 2, fill=GOLD + (a,))
    ctext(d, y - 23, label, f, NAVY + (a,), sp=2)

def headline(im, t, lines, y=46, t0=0.0, sizes=(66, 46), cols=(WHITE, GOLD), gap=8, mw=W - 70):
    d = ImageDraw.Draw(im); yy = y
    for k, ln in enumerate(lines):
        e = ease((t - t0 - k * .35) / .45); a = int(255 * e)
        f = fit(d, ln, 'Montserrat-900', sizes[min(k, len(sizes) - 1)], mw)
        ctext(d, yy + (1 - e) * 20, ln, f, cols[min(k, len(cols) - 1)] + (a,))
        yy += f.size + gap
    return yy

def label(im, cx, y, txt, e, size=30, col=GOLD):
    if e <= 0: return
    d = ImageDraw.Draw(im); f = F('Montserrat-900', size); a = int(255 * e)
    w = tl(d, txt, f, 3) + 50; d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + size + 26), (size + 26) / 2, fill=NAVY + (int(220 * e),), outline=col + (a,), width=2)
    ctext(d, y + 11, txt, f, col + (a,), cx=cx, sp=3)

# ---------- scenes ----------
PED = C.get('ped', [[170, 1150], [540, 1160], [910, 1150]])

def scene_slots(im, t):
    trip = C['cycle'] if 'cycle' in C else [{'p': C['products'], 'lab': None}]
    seg = C.get('seg', 1.6); st = 0.9
    idx = 0 if len(trip) == 1 else min(len(trip) - 1, int(max(0, t - st) // seg))
    cur = trip[idx]; tloc = t - st - idx * seg if len(trip) > 1 else t - st
    for k in range(3):
        cx, base = PED[k]; glow(im, cx, base - 120, 150, 150, 55)
        p = prod(cur['p'][k], C.get('ph', 330), C.get('maxw'))
        e = bounce((tloc - k * .18) / .55)
        if e <= 0: continue
        yoff = (1 - e) * -700
        put_prod(im, p, cx, base + yoff, a=min(1, e * 1.5), shadow=e > .9)
    t2 = C.get('stamp_t', st + len(trip) * seg if len(trip) > 1 else 2.6)
    if cur.get('lab'): label(im, W / 2, C.get('lab_y', 700), cur['lab'], ease((tloc - .3) / .3) * (1 - ease((t - t2) / .3)), size=38)
    C['cta_t'] = t2 + 1.4
    stamp(im, C.get('sx', W / 2), C.get('sy', 520), C.get('sr', 150), (t - t2) / .6)
    price_line(im, C.get('ply', 720 if len(trip) == 1 else 700), ease((t - t2 - .5) / .6))

def scene_gift(im, t):
    bx, by = C.get('box', [390, 905]); glow(im, bx, by - 80, 260, 200, 90 * ease((t - .3) / .6))
    names = C['products']; offs = [(-170, 40, -8), (0, 0, 0), (170, 40, 8)]
    for k in (0, 2, 1):
        e = ease((t - 1.0 - k * .2) / .9)
        if e <= 0: continue
        dx, dy, rot = offs[k]; p = prod(names[k], int(300 * (.4 + .6 * e)))
        p = p.rotate(rot * e, resample=Image.BICUBIC, expand=True)
        put_prod(im, p, bx + dx * e, by - 30 + dy - 260 * e, a=min(1, e * 2), shadow=False)
    stamp(im, C.get('sx', 830), C.get('sy', 620), C.get('sr', 140), (t - 2.6) / .6, rot=10)
    C['cta_t'] = 4.2

def scene_calc(im, t):
    d = ImageDraw.Draw(im); Y = C.get('cdy', 0)
    e1 = back((t - .3) / .5); e2 = ease((t - 1.3) / .4); e3 = back((t - 2.2) / .5); e4 = ease((t - 3.1) / .6)
    if e1 > 0:
        f = F('Montserrat-900', 150 * max(e1, .01)); ctext(d, 250 + Y - f.size * .1, '139 LEI', f, WHITE + (int(255 * min(1, e1)),))
    if e2 > 0: ctext(d, 450 + Y, '÷  3  PRODUSE', F('Montserrat-800', 64), GOLD + (int(255 * e2),), sp=2)
    if e3 > 0:
        d.line([(240, 560 + Y), (840, 560 + Y)], fill=GOLD + (int(200 * min(1, e3)),), width=4)
        f = F('Montserrat-900', 112 * max(e3, .01)); ctext(d, 585 + Y, '= 46 LEI', f, GOLD + (int(255 * min(1, e3)),))
        ctext(d, 720 + Y, 'PE BUCATĂ', F('Montserrat-800', 44), WHITE + (int(255 * min(1, e3)),), sp=4)
    if e4 > 0:
        f2 = F('Montserrat-600', 40); t2 = 'în loc de 54–67 lei'; w = tl(d, t2, f2); x = W / 2 - w / 2
        d.text((x, 790 + Y), t2, font=f2, fill=GREY + (int(255 * e4),))
        sx = x + tl(d, 'în loc de ', f2); k = ease((e4 - .4) / .6)
        if k > 0: d.line([(sx - 4, 818 + Y), (sx - 4 + (x + w - sx + 8) * k, 808 + Y)], fill=(230, 70, 70, int(255 * e4)), width=4)
    names = C['products']
    for k in range(3):
        e = ease((t - 3.4 - k * .15) / .5)
        if e > 0: put_prod(im, prod(names[k], C.get('ph', 240)), PED[k][0], PED[k][1] + (1 - e) * 300, a=e)
    C['cta_t'] = 4.4
    ship_pill(im, W / 2, 870 + Y, ease((t - 4.0) / .45), .9)

def scene_ugc(im, t):
    names = C['products']; xs = C.get('xs', [640, 800, 960]); base = C.get('base', 1150)
    for k in range(3):
        e = ease((t - .9 - k * .25) / .5)
        if e > 0: put_prod(im, prod(names[k], C.get('ph', 250), C.get('maxw')), xs[k], base - (1 - e) * 60, a=e)
    stamp(im, C.get('sx', 200), C.get('sy', 520), C.get('sr', 125), (t - 2.2) / .6, rot=-10)
    C['cta_t'] = 3.8

def scene_compare(im, t):
    d = ImageDraw.Draw(im)
    e1 = ease((t - .6) / .6); e2 = ease((t - 1.6) / .6)
    if e1 > 0:
        put_prod(im, prod(C['single'], 300), PED[0][0], PED[0][1], a=e1, grey=True); d = ImageDraw.Draw(im)
        ctext(d, 560, '1 PRODUS', F('Montserrat-800', 34), GREY + (int(255 * e1),), cx=PED[0][0] + 10, sp=3)
        ctext(d, 612, '54–67 LEI', F('Montserrat-900', 50), GREY + (int(255 * e1),), cx=PED[0][0] + 10)
    if e2 > 0:
        cx = 735; glow(im, cx, 1000, 280, 180, 70 * e2)
        for k, (dx, ph) in enumerate([(-195, 260), (195, 260), (0, 300)]):
            put_prod(im, prod(C['products'][k], ph), cx + dx, PED[1][1] + 10 - (1 - e2) * 80 + (0 if k < 2 else 8), a=e2)
        d = ImageDraw.Draw(im)
        ctext(d, 560, '3 PRODUSE', F('Montserrat-800', 34), GOLD + (int(255 * e2),), cx=cx, sp=3)
        ctext(d, 600, '139 LEI', F('Montserrat-900', 84), WHITE + (int(255 * e2),), cx=cx)
    ev = back((t - 1.3) / .4)
    if ev > 0:
        r = 46 * ev; d.ellipse((410 - r, 655 - r, 410 + r, 655 + r), fill=GOLD); ctext(d, 655 - 24 * ev, 'VS', F('Montserrat-900', 40 * max(ev, .01)), NAVY, cx=410)
    C['cta_t'] = 4.0


def check(d, x, y, r, a=255):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), fill=GOLD + (a,))
    d.line([(x + r * .5, y + r * 1.0), (x + r * .9, y + r * 1.4), (x + r * 1.55, y + r * .6)], fill=NAVY + (a,), width=max(3, int(r * .32)), joint='curve')

def scene_pack(im, t):
    names = C['products']; xs = C['xs']; base = C['base']
    for k in range(3):
        b = base[k] if isinstance(base, list) else base
        e = ease((t - .9 - k * .25) / .5)
        if e > 0: put_prod(im, prod(names[k], C.get('ph', 300), C.get('maxw')), xs[k], b - (1 - e) * 60, a=e)
    # benefit list
    y = C.get('ben_y', 205); fs = C.get('ben_s', 32); x0 = C.get('ben_x', 60)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rows = []
    for k, (nm, tx) in enumerate(C['ben']):
        e = ease((t - .5 - k * .3) / .4); rows.append(e)
    pw = C.get('ben_w', W - 2 * x0 + 20)
    d.rounded_rectangle((x0 - 24, y - 20, x0 - 24 + pw, y + len(C['ben']) * (fs * 2 + 18) + 6), 26, fill=NAVY + (int(C.get('ben_a', 200) * ease(t / .5)),))
    for k, (nm, tx) in enumerate(C['ben']):
        e = rows[k]
        if e <= 0: continue
        a = int(255 * e); yy = y + k * (fs * 2 + 18); xx = x0 + (1 - e) * -40
        check(d, xx, yy + 4, fs * .62, a)
        d.text((xx + fs * 1.65, yy - 2), nm, font=F('Montserrat-900', fs * .7), fill=GOLD + (a,))
        f = fit(d, tx, 'Montserrat-800', fs, pw - fs * 2.4); d.text((xx + fs * 1.65, yy + fs * .78), tx, font=f, fill=WHITE + (a,))
    im.alpha_composite(lay)
    stamp(im, C.get('sx', 870), C.get('sy', 560), C.get('sr', 115), (t - 2.2) / .6, rot=-10)
    C['cta_t'] = 3.8

def frame(i):
    t = i / FPS; im = bg.copy()
    {'slots': scene_slots, 'gift': scene_gift, 'calc': scene_calc, 'ugc': scene_ugc, 'compare': scene_compare, 'pack': scene_pack}[M](im, t)
    if C.get('h1'): headline(im, t, C['h1'], y=C.get('hy', 46), t0=C.get('h_t0', 0), sizes=C.get('hs', (66, 46)), cols=[tuple(c) for c in C.get('hc', [WHITE, GOLD])])
    if C.get('ship_y'): ship_pill(im, C.get('ship_x', W / 2), C['ship_y'], ease((t - C.get('ship_t', C.get('cta_t', 4.6) - .5)) / .45), C.get('ship_s', 1.0))
    if C.get('price_y'): price_line(im, C['price_y'], ease((t - C.get('price_t', 3.0)) / .6), size=C.get('price_s', 40))
    if C.get('trust'): ctext(ImageDraw.Draw(im), C.get('trust_y', H - 150), '100% NATURAL  ·  FABRICAT ÎN ROMÂNIA', F('Montserrat-600', 24), GOLD + (int(255 * ease((t - C.get('cta_t', 4.6)) / .4)),), sp=3)
    cta(im, t)
    if not os.environ.get('PREVIEW'): ImageDraw.Draw(im).rectangle((0, H - 6, int(W * t / DUR), H), fill=GOLD + (200,))
    return im.convert('RGB')

if __name__ == '__main__':
    if os.environ.get('PREVIEW'):
        frame(N - 1).save(OUT + '.jpg', quality=90); sys.exit()
    FR = OUT + '_fr'; os.makedirs(FR, exist_ok=True)
    for i in range(N): frame(i).save(f'{FR}/{i:04d}.jpg', quality=92)
    mus = C.get('music', 'of/music.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{FR}/%04d.jpg', '-i', mus, '-filter_complex',
                    f'[1:a]atrim=0:{DUR},afade=t=in:d=0.3,afade=t=out:st={DUR - .9}:d=0.9[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT + '.mp4'], check=True)
    frame(N - 1).save(OUT + '.jpg', quality=94); subprocess.run(['rm', '-rf', FR])
