import sys, os, re, subprocess, math, random, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)
exec(open('scripts.py').read())
CFG = json.load(open('cfg.json'))
KEY = sys.argv[1]
C = CFG[KEY]
W, H, FPS = 1080, 1920, 30
FD = '/home/user/respival/brand/fonts/'
def MO(s, w=900): return ImageFont.truetype(FD + f'Montserrat-{w}.ttf', s)
YEL = (255, 214, 0)
KW = [k.upper() for k in C['kw']]
TARGET = None
PRINTONLY = os.environ.get('PRINTONLY')

def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}', shell=True))
def silences(f):
    o = subprocess.run(f'ffmpeg -hide_banner -i {f} -af silencedetect=n=-35dB:d=0.3 -f null -', shell=True, capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    return list(zip(s, e))
os.makedirs('build', exist_ok=True)
GAP = 0.4; ENDMIN = 5.0
groups = G[KEY]; segs = V[KEY]['segs']
_raw = 0.0
for gi in range(len(groups)):
    run(f'ffmpeg -v error -y -i vo/{KEY}_{gi}.wav -af "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse" build/{KEY}_raw{gi}.wav')
    _raw += dur(f'build/{KEY}_raw{gi}.wav')
TEMPO = 1.05
print(KEY, 'raw', round(_raw, 1), 'tempo', round(TEMPO, 3))
t0 = 0.0; seg_times = []; cap_list = []; wavs = []
for gi, g in enumerate(groups):
    src = f'vo/{KEY}_{gi}.wav'; out = f'build/{KEY}_{gi}.wav'
    run(f'ffmpeg -v error -y -i {src} -af "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,atempo={TEMPO:.3f},loudnorm=I=-16:TP=-1.5" -ar 48000 -ac 1 {out}')
    d = dur(out); sil = silences(out); wavs.append((out, t0))
    ends = [e for s, e in sil]
    sents = []
    for si in g:
        for s in re.split(r'(?<=[.?!…:])\s+', segs[si]['t'].strip()):
            if s: sents.append((si, s))
    tot = sum(len(s) for _, s in sents)
    acc = 0; starts = []
    for _, s in sents:
        est = acc / tot * d
        if ends and acc > 0:
            near = min(ends, key=lambda e: abs(e - est))
            if abs(near - est) < 1.2 and (not starts or near > starts[-1] + 0.4): est = near
        starts.append(est); acc += len(s)
    starts.append(d)
    for k, (si, s) in enumerate(sents):
        a, b = starts[k], starts[k + 1]
        words = s.split(); n = max(1, math.ceil(len(words) / 4))
        per = math.ceil(len(words) / n); chunks = [' '.join(words[i:i + per]) for i in range(0, len(words), per)]
        cl = sum(len(c) for c in chunks); x = a
        for c in chunks:
            y = x + (b - a) * len(c) / cl
            cap_list.append((t0 + x, t0 + y, c)); x = y
    for si in g:
        idx = [k for k, (s2, _) in enumerate(sents) if s2 == si]
        seg_times.append((si, t0 + starts[idx[0]], t0 + starts[idx[-1] + 1]))
    t0 += d + GAP
VEND = t0 - GAP
END = ENDMIN
TOTAL = VEND + END
NF = int(TOTAL * FPS)
print(KEY, 'total', round(TOTAL, 1))

# ---------- shot plan: every 5s clip gives up to 3 sub-shots (different time range + crop) ----------
MAXS = 2.6
seg_times.sort()
bounds = [0.0] + [a for si, a, b in seg_times[1:]] + [VEND]
shots = []
for k, (si, a, b) in enumerate(seg_times):
    a = bounds[k]; b = bounds[k + 1] if k + 1 < len(seg_times) else VEND
    L = segs[si]['shots']; n = len(L)
    m = max(2 * n, math.ceil((b - a) / MAXS))
    if si == len(segs) - 1: m = max(m, 2 * n)
    m = min(m, 3 * n)
    for j in range(m):
        ci = j * n // m; j0 = -(-ci * m // n)  # sub-cadrele aceluiași clip consecutiv (A1 A2 B1 B2), nu alternat
        shots.append([a + (b - a) * j / m, a + (b - a) * (j + 1) / m, L[ci], j - j0])
shots.append([VEND, TOTAL, 'CTA', 0])
PROD_T = next(s[0] for s in shots if s[2].endswith('_prod'))
XRAY_T = next((s[0] for s in shots if s[2] == 'h_anat'), 0.0)
TALK = C.get('talk', [])
# talk sub-shots: lipsync clip covers consecutive pieces
LS = {}
for nm in TALK:
    off = 0.0; parts = []
    for s in shots:
        if s[2] == nm: parts.append((s[0], s[1], off)); off += s[1] - s[0]
    LS[nm] = parts
json.dump({'shots': shots, 'ls': LS, 'prod_t': PROD_T, 'total': TOTAL}, open(f'build/{KEY}_plan.json', 'w'), indent=0)
print('shots', len(shots), 'max', round(max(b - a for a, b, n, r in shots[:-1]), 2), 'prod_t', round(PROD_T, 1))
for nm, p in LS.items(): print('talk', nm, round(sum(b - a for a, b, o in p), 2))

# voice-only track (for lipsync slices)
inp = ' '.join(f'-i {w}' for w, _ in wavs)
dl = ';'.join(f'[{i}:a]adelay={int(o*1000)}|{int(o*1000)}[a{i}]' for i, (w, o) in enumerate(wavs))
mx = ''.join(f'[a{i}]' for i in range(len(wavs)))
n = len(wavs)
run(f'ffmpeg -v error -y {inp} -filter_complex "{dl};{mx}amix=inputs={n}:normalize=0,apad=whole_dur={TOTAL:.2f}[v]" -map "[v]" -ar 48000 -ac 1 build/{KEY}_voice.wav')
if PRINTONLY: sys.exit()

PADF = f'aevalsrc=0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.07*t))+0.04*sin(2*PI*164.8*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.03*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.09*t+2))+0.02*sin(2*PI*277.2*t)*(0.5+0.5*sin(2*PI*0.04*t)):s=48000:d={TOTAL:.2f},lowpass=f=900,volume=0.18,afade=t=in:d=2,afade=t=out:st={TOTAL-3:.2f}:d=3[pad]'
run(f"ffmpeg -v error -y -f lavfi -i \"aevalsrc='(0.5*sin(2*PI*1568*t)+0.25*sin(2*PI*3136*t)+0.15*sin(2*PI*4704*t)+0.1*sin(2*PI*2349*t))*exp(-3.2*t)':s=48000:d=2.5\" -af volume=0.55 build/{KEY}_ding.wav")
run(f"ffmpeg -v error -y -f lavfi -i \"anoisesrc=c=pink:a=0.5:d=1.6:r=48000\" -af \"lowpass=f=1200,highpass=f=120,afade=t=in:d=0.6:curve=qsin,afade=t=out:st=0.7:d=0.9,volume=0.5\" build/{KEY}_whoosh.wav")
CT = int((TOTAL - END) * 1000)
run(f'ffmpeg -v error -y -i build/{KEY}_voice.wav -i build/{KEY}_ding.wav -i build/{KEY}_whoosh.wav -i build/{KEY}_ding.wav -filter_complex "[1:a]adelay={int(PROD_T*1000)}|{int(PROD_T*1000)}[dg];[2:a]adelay={int(XRAY_T*1000)}|{int(XRAY_T*1000)}[wh];[3:a]volume=0.6,adelay={CT}|{CT}[d2];{PADF};[0:a][pad][dg][wh][d2]amix=inputs=5:normalize=0,apad=whole_dur={TOTAL:.2f}[out]" -map "[out]" -ar 48000 -ac 2 build/{KEY}_mix.wav')
def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
os.makedirs('out', exist_ok=True)
with open(f'out/{KEY}.srt', 'w') as fh:
    for k, (a, b, c) in enumerate(cap_list): fh.write(f"{k+1}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
with open(f'out/{KEY}_shots.md', 'w') as fh:
    fh.write(f'# {KEY} — listă cadre\n\nDurată totală: {TOTAL:.1f}s · cadre: {len(shots)} · produs prima dată la {PROD_T:.1f}s\n\n| # | start | durată | cadru |\n|---|---|---|---|\n')
    for i, (a, b, nm, r) in enumerate(shots): fh.write(f'| {i+1} | {a:.2f} | {b-a:.2f} | {nm}{"" if nm=="CTA" else " v"+str(r)} |\n')

# ---------- CTA ----------
prod = Image.open(C['cut']).convert('RGBA')
bb = prod.getbbox(); prod = prod.crop(bb)
PC = {}
def P(h):
    h = int(h) // 2 * 2
    if h not in PC: PC[h] = prod.resize((int(prod.width * h / prod.height), h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return PC[h]
def text_c(d, cx, y, txt, f, fill, stroke=0, sc=(0, 0, 0)):
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
def rr(d, box, r, fill): d.rounded_rectangle(box, r, fill=fill)
GLOWI = Image.new('RGBA', (1300, 1300), (0, 0, 0, 0))
ImageDraw.Draw(GLOWI).ellipse((250, 250, 1050, 1050), fill=tuple(C['glow']) + (150,))
GLOWI = GLOWI.filter(ImageFilter.GaussianBlur(120))
SH = Image.new('RGBA', (700, 200), (0, 0, 0, 0)); ImageDraw.Draw(SH).ellipse((80, 60, 620, 140), fill=(0, 0, 0, 170)); SH = SH.filter(ImageFilter.GaussianBlur(25))
DISC = C['disc']
def wrap(d, txt, f, mw):
    words = txt.split(); lines = []; cur = ''
    for wd in words:
        if d.textlength((cur + ' ' + wd).strip(), font=f) > mw: lines.append(cur); cur = wd
        else: cur = (cur + ' ' + wd).strip()
    return lines + [cur]
def scene_cta(t, lt, bgf):
    img = bgf.convert('RGB').filter(ImageFilter.GaussianBlur(14))
    img = ImageEnhance.Brightness(img).enhance(0.45).convert('RGBA')
    img.alpha_composite(GLOWI, (W // 2 - 650, 820 - 650))
    d = ImageDraw.Draw(img)
    a = min(1, lt / 0.4)
    text_c(d, W / 2, 300 + int((1 - a) * -40), C['title'], MO(86), (255, 255, 255, int(255 * a)), 4, (0, 0, 0))
    text_c(d, W / 2, 410, C['sub'], MO(40, 800), tuple(C['acc']) + (int(255 * a),), 3, (0, 0, 0))
    # product: pop-in, then slow Y-rotation wobble + float
    s = 0.6 + 0.4 * min(1, lt / 0.5) ** 0.6
    h = int(620 * s * (1 + 0.025 * math.sin(lt * 1.6)))
    p = P(h)
    sx = 0.9 + 0.1 * math.cos(lt * 1.3)
    p = p.resize((max(2, int(p.width * sx)), p.height), Image.BILINEAR).rotate(3 * math.sin(lt * 1.1), Image.BICUBIC, expand=True)
    cy = 820 + int(14 * math.sin(lt * 1.6))
    img.alpha_composite(SH.resize((int(p.width * 1.2), 160)), (int(W / 2 - p.width * 0.6), cy + h // 2 - 70))
    img.alpha_composite(p, (int(W / 2 - p.width / 2), int(cy - p.height / 2)))
    d = ImageDraw.Draw(img)
    for k, ln in enumerate(C['lines']):
        b2 = min(1, max(0, (lt - 0.6 - k * 0.3) / 0.3))
        text_c(d, W / 2, 1200 + k * 62, ln, MO(42, 800), (255, 255, 255, int(255 * b2)), 3, (0, 0, 0))
    pul = 1 + 0.05 * math.sin(lt * 6)
    bw, bh = 780 * pul, 150 * pul; cy2 = 1420
    rr(d, (W / 2 - bw / 2, cy2 - bh / 2, W / 2 + bw / 2, cy2 + bh / 2), 75, YEL)
    text_c(d, W / 2 - 30, cy2 - 40 * pul, 'COMANDĂ ACUM', MO(int(62 * pul)), (10, 30, 35))
    ax = W / 2 + 300 * pul + 12 * math.sin(lt * 6)
    d.polygon([(ax - 26, cy2 - 30), (ax + 22, cy2), (ax - 26, cy2 + 30)], fill=(10, 30, 35))
    if t >= TOTAL - 3.0:
        a2 = min(1, (t - (TOTAL - 3.0)) / 0.3)
        f2 = MO(25, 600)
        for k, ln in enumerate(wrap(d, DISC, f2, 960)): text_c(d, W / 2, 1540 + k * 36, ln, f2, (235, 240, 238, int(255 * a2)), 2, (0, 0, 0))
    return img

# ---------- sources ----------
VAR = [(0.0, 1.0, 0.5, 0.5), (2.45, 1.0, 0.5, 0.5), (1.2, 1.0, 0.5, 0.5)]
class ClipSrc:
    def __init__(self, path, dur_needed, rep, start=None):
        cd = dur(path)
        st, z, fx, fy = VAR[rep % 3]
        if start is not None: st = start
        else: st = rep * dur_needed  # continuă acțiunea de unde a rămas sub-cadrul anterior
        speed = 1.0
        if st + dur_needed > cd - 0.05:
            st = max(0.0, cd - 0.05 - dur_needed)
            if dur_needed > cd - 0.05: st = 0.0; speed = dur_needed / (cd - 0.05)
        zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
        vf = f"setpts={speed:.4f}*(PTS-STARTPTS),scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},fps={FPS}"
        self.p = subprocess.Popen(f'ffmpeg -v error -ss {st:.3f} -i {path} -vf "{vf}" -f rawvideo -pix_fmt rgb24 -', shell=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.last = None
    def frame(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer('RGB', (W, H), b).convert('RGBA')
        return self.last
    def close(self):
        self.p.stdout.close(); self.p.kill()

# ---------- captions ----------
CY = C.get('cap_y', 1300)
def cap_img(txt, act):
    f = MO(64); words = txt.split(); lines = []; cur = []
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    for wd in words:
        if tmp.textlength(' '.join(cur + [wd]).upper(), font=f) > 940 and cur: lines.append(cur); cur = [wd]
        else: cur.append(wd)
    lines.append(cur)
    im = Image.new('RGBA', (W, 96 * len(lines) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = 0
    for li, ln in enumerate(lines):
        tw = d.textlength(' '.join(ln).upper(), font=f); x = (W - tw) / 2; y = 20 + li * 96
        for wd in ln:
            u = wd.upper(); core = re.sub(r'[^\wĂÂÎȘȚ-]', '', u)
            kw = any(core.startswith(k2) for k2 in KW)
            col = YEL if kw else (255, 255, 255)
            if k == act:
                tw2 = d.textlength(u, font=f)
                d.rounded_rectangle((x - 10, y - 2, x + tw2 + 10, y + 82), 14, fill=(214, 28, 48))
            d.text((x, y), u, font=f, fill=col, stroke_width=5, stroke_fill=(0, 0, 0))
            x += d.textlength(u + ' ', font=f); k += 1
    return im
HOOK = V[KEY]['hook']
def hook_img():
    f = MO(70); tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    words = HOOK.split(); lines = []; cur = []
    for wd in words:
        if tmp.textlength(' '.join(cur + [wd]), font=f) > 900 and cur: lines.append(cur); cur = [wd]
        else: cur.append(wd)
    lines.append(cur)
    hgt = 95 * len(lines) + 60
    im = Image.new('RGBA', (W, hgt + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rr(d, (50, 10, W - 50, 10 + hgt), 36, (220, 20, 40, 240))
    for i, ln in enumerate(lines): text_c(d, W / 2, 40 + i * 95, ' '.join(ln), f, (255, 255, 255))
    return im
HOOKI = hook_img()
def vignette():
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a = np.clip((r - 0.75) / 0.6, 0, 1) * 140
    bot = np.clip((yy - H * 0.55) / (H * 0.45), 0, 1) * 110
    m = np.maximum(a, bot).astype('uint8')
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); im.putalpha(Image.fromarray(m)); return im
VIGN = vignette()

# ---------- render ----------
F0 = int(os.environ.get('F0', '0')); F1 = int(os.environ.get('F1', '0')) or NF
out = os.environ.get('OUT', f'out/{KEY}.mp4')
aud = f'-ss {F0/FPS:.3f} -i build/{KEY}_mix.wav' if F0 else f'-i build/{KEY}_mix.wav'
enc = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - {aud} -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {out}', shell=True, stdin=subprocess.PIPE)
si = -1; src = None; ci = 0; ctabg = None
for fi in range(F0, F1):
    t = fi / FPS
    while si + 1 < len(shots) and t >= shots[si + 1][0]:
        if src: src.close()
        si += 1; a, b, name, rep = shots[si]
        if name == 'CTA': src = ClipSrc(f'clip/{C["cta_bg"]}.mp4', b - a, 2)
        elif name in LS and os.path.exists(f'clip/{name}_ls.mp4'):
            off = next(o for a2, b2, o in LS[name] if abs(a2 - a) < 1e-6)
            src = ClipSrc(f'clip/{name}_ls.mp4', b - a, rep, start=off)
        else: src = ClipSrc(f'clip/{name}.mp4', b - a, rep)
        if fi > F0 and si > 0 and fi != int(math.ceil(a * FPS)): pass
    a, b, name, rep = shots[si]; lt = t - a
    if name == 'CTA':
        fr = scene_cta(t, lt, src.frame())
    else:
        fr = src.frame().copy()
        sat = 0.68 if t < PROD_T else 1.15
        fr = ImageEnhance.Color(fr.convert('RGB')).enhance(sat).convert('RGBA')
        fr.alpha_composite(VIGN)
        if t < 5.0:
            k = min(1, t / 0.12)
            hi = HOOKI if k >= 1 else HOOKI.resize((int(W * (0.8 + 0.2 * k)), int(HOOKI.height * (0.8 + 0.2 * k))))
            fr.alpha_composite(hi, ((W - hi.width) // 2, 300))
        while ci < len(cap_list) and cap_list[ci][1] <= t: ci += 1
        if ci < len(cap_list) and cap_list[ci][0] <= t:
            ca, cb, ct = cap_list[ci]; ws = ct.split(); L = sum(len(w) + 1 for w in ws); u = (t - ca) / max(0.01, cb - ca) * L; acc = 0; act = len(ws) - 1
            for wi, w in enumerate(ws):
                acc += len(w) + 1
                if u < acc: act = wi; break
            c = cap_img(ct, act)
            fr.alpha_composite(c, (0, CY - c.height // 2))
    enc.stdin.write(fr.convert('RGB').tobytes())
    if fi % 900 == 0: print(KEY, fi, '/', NF, flush=True)
if src: src.close()
enc.stdin.close(); enc.wait()
print('done', out)
