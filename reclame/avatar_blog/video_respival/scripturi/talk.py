"""Cheap informative reel: still photo + slow zoom + voiceover + captions + product card.
python3 talk.py cfg.json out.mp4"""
import sys, json, os, subprocess, shutil, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
C = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 30
FD = '/home/user/respival/brand/fonts/'
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', int(s))
NAVY = (9, 20, 40); GOLD = (222, 184, 92); WHITE = (255, 255, 255)
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', C['voice']]).decode()) + 0.8
N = int(dur * FPS)
if C.get('bgframes'): C['_nf'] = len(os.listdir(C['bgframes']))
src = Image.open(C['image']).convert('RGB'); s = H / src.height
src = src.resize((round(src.width * s), H), Image.LANCZOS)
x0 = (src.width - W) // 2; src = src.crop((x0, 0, x0 + W, H))
prod = Image.open(C['product']).convert('RGBA'); ph = C.get('ph', 560)
prod = prod.resize((round(prod.width * ph / prod.height), ph), Image.LANCZOS)
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def wrap(d, txt, f, mw):
    out, line = [], ''
    for w in txt.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=f) > mw and line: out.append(line); line = w
        else: line = t
    out.append(line); return out
def box_text(im, txt, y, e, size=58, col=WHITE, bg=NAVY + (215,)):
    if e <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('Montserrat-800', size)
    lines = wrap(d, txt, f, W - 160); lh = size * 1.25; h = lh * len(lines) + 40
    wmax = max(d.textlength(l, font=f) for l in lines)
    yy = y + (1 - e) * 30; a = int(255 * e)
    d.rounded_rectangle((W / 2 - wmax / 2 - 36, yy, W / 2 + wmax / 2 + 36, yy + h), 30, fill=bg[:3] + (int(bg[3] * e),))
    for i, l in enumerate(lines):
        d.text((W / 2 - d.textlength(l, font=f) / 2, yy + 18 + i * lh), l, font=f, fill=col + (a,))
    im.alpha_composite(lay)
def checklist(im, items, t, y):
    shown = [(txt, t0) for txt, t0 in items if t >= t0]
    if not shown: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('Montserrat-800', 50)
    h = 40 + 92 * len(items)
    d.rounded_rectangle((70, y, W - 70, y + h), 34, fill=NAVY + (215,))
    for i, (txt, t0) in enumerate(shown):
        e = ease((t - t0) / .35); a = int(255 * e); yy = y + 28 + i * 92; x = 110 - (1 - e) * 30
        d.ellipse((x, yy + 4, x + 56, yy + 60), fill=GOLD + (a,))
        d.line([(x + 14, yy + 32), (x + 25, yy + 44), (x + 43, yy + 20)], fill=NAVY + (a,), width=7)
        d.text((x + 80, yy + 2), txt, font=f, fill=WHITE + (a,))
    im.alpha_composite(lay)
def frame(i):
    t = i / FPS; z = 1 + 0.08 * t / dur
    if C.get('bgframes'):
        fs = C['_nf']; im = Image.open('%s/%05d.jpg' % (C['bgframes'], min(fs, i + 1))).convert('RGBA')
    else:
        zw, zh = int(W / z), int(H / z); cx, cy = W / 2, H * .42
        im = src.crop((int(cx - zw / 2), int(cy - zh * .42), int(cx - zw / 2) + zw, int(cy - zh * .42) + zh)).resize((W, H), Image.LANCZOS).convert('RGBA')
    pt = C['prod_t']
    if t >= pt and C.get('card') == 'side':
        e = ease((t - pt) / .5)
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((870 - 200, 700 - 260, 870 + 200, 700 + 260), fill=GOLD + (int(120 * e),))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
        p = prod.copy(); p.putalpha(p.getchannel('A').point(lambda v: int(v * e)))
        im.alpha_composite(p, (int(870 - p.width / 2), int(480 + (1 - e) * 60)))
        box_text(im, C['prod_name'], 360, e, size=60, col=GOLD)
        for k, (txt, t0) in enumerate(C['prod_lines']):
            box_text(im, txt, 1150 + k * 105, ease((t - t0) / .4), size=42)
        e2 = ease((t - C['cta_t']) / .4)
        if e2 > 0:
            d = ImageDraw.Draw(im); f = F('Montserrat-900', 50); tt = C.get('cta', 'LINKUL ESTE MAI JOS  ↓')
            w = d.textlength(tt, font=f) + 110; puls = 1 + .03 * math.sin(t * 6); bw, bh = w * puls, 100 * puls
            d.rounded_rectangle((W / 2 - bw / 2, 1530 - bh / 2, W / 2 + bw / 2, 1530 + bh / 2), bh / 2, fill=GOLD + (int(255 * e2),))
            d.text((W / 2 - d.textlength(tt, font=f) / 2, 1530 - 32), tt, font=f, fill=NAVY + (int(255 * e2),))
    elif t >= pt:  # darken + product card
        e = ease((t - pt) / .5)
        im.alpha_composite(Image.new('RGBA', (W, H), NAVY + (int(150 * e),)))
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((W / 2 - 330, 780 - 300, W / 2 + 330, 780 + 300), fill=GOLD + (int(110 * e),))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(70)))
        p = prod.copy(); p.putalpha(p.getchannel('A').point(lambda v: int(v * e)))
        im.alpha_composite(p, (int(W / 2 - p.width / 2), int(1060 - ph + (1 - e) * 80)))
        d = ImageDraw.Draw(im); f = F('Montserrat-900', 96); tt = C['prod_name']
        d.text((W / 2 - d.textlength(tt, font=f) / 2, 360 - (1 - e) * 20), tt, font=f, fill=GOLD + (int(255 * e),))
        for k, (txt, t0) in enumerate(C['prod_lines']):
            box_text(im, txt, 1100 + k * 105, ease((t - t0) / .4), size=42)
        e2 = ease((t - C['cta_t']) / .4)
        if e2 > 0:
            d = ImageDraw.Draw(im); f = F('Montserrat-900', 50); tt = C.get('cta', 'LINKUL ESTE MAI JOS  ↓')
            w = d.textlength(tt, font=f) + 110; puls = 1 + .03 * math.sin(t * 6)
            bw, bh = w * puls, 100 * puls
            d.rounded_rectangle((W / 2 - bw / 2, 1500 - bh / 2, W / 2 + bw / 2, 1500 + bh / 2), bh / 2, fill=GOLD + (int(255 * e2),))
            d.text((W / 2 - d.textlength(tt, font=f) / 2, 1500 - 32), tt, font=f, fill=NAVY + (int(255 * e2),))
    else:
        for txt, a, b in C['caps']:
            if a <= t < b: box_text(im, txt, C.get('cap_y', 1180), ease((t - a) / .25), size=C.get('cap_s', 58))
        if 'check' in C and C['check_t'][0] <= t < C['check_t'][1]:
            box_text(im, C['check_title'], 950, 1, size=52, col=GOLD)
            checklist(im, C['check'], t, 1100)
    if C.get('hook') and t < C.get('hook_end', 4.5):
        box_text(im, C['hook'], 400, ease(t / .3), size=64, col=GOLD)
    return im.convert('RGB')
FR = OUT + '_fr'; os.makedirs(FR, exist_ok=True)
if os.environ.get('PREVIEW'):
    for tt in json.loads(os.environ['PREVIEW']): frame(int(tt * FPS)).save(f'{OUT}_{tt}.jpg', quality=88)
    sys.exit()
for i in range(N): frame(i).save(f'{FR}/{i:05d}.jpg', quality=90)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{FR}/%05d.jpg', '-i', C.get('audio_src', C['voice']), '-filter_complex', '[1:a]apad,atrim=0:%.2f[a]' % dur,
                '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT], check=True)
shutil.rmtree(FR)
