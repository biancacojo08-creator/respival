# render.py: poveste ilustrată (stil benzi desenate) -> video 9:16 cu Ken Burns, fade, voce, subtitrări 2 rânduri
import os, sys, json, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R)
from story import SEGS
FONTS = '/home/user/respival/brand/fonts'
W, H, FPS = 1080, 1920, 30
TEMPO, GAP, XF = 1.12, 0.22, 0.35
os.makedirs('build', exist_ok=True); os.makedirs('out', exist_ok=True)
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
def ats(t): cs = int(round(t * 100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'

# ---- voice: speed up, timeline ----
T = []; t = 0.25
for i in range(len(SEGS)):
    o = f'build/v{i}.wav'
    if not os.path.exists(o): run(f'ffmpeg -nostdin -v error -y -i vo/{i}.wav -af atempo={TEMPO} -ar 48000 {o}')
    d = dur(o); T.append((t, t + d)); t += d + GAP
END = t + 0.9

# ---- offer card (no AI) ----
def offer_card():
    bg = Image.open('img/u35.jpg').convert('RGB').resize((W, int(W * 1344 / 768))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(14))
    im = Image.blend(bg, Image.new('RGB', (W, H), (28, 18, 10)), 0.55).convert('RGBA'); d = ImageDraw.Draw(im)
    F = lambda w, s: ImageFont.truetype(f'{FONTS}/Montserrat-{w}.ttf', s)
    def ct(y, txt, f, col):
        d.text((W / 2 - d.textlength(txt, font=f) / 2, y), txt, font=f, fill=col)
    p = Image.open('../xmas/cut2/UroNova_Forte.png').convert('RGBA'); p = p.resize((int(540 * p.width / p.height), 540), Image.LANCZOS)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((190, 520, 890, 1100), fill=(255, 210, 120, 120)); im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(80)))
    ct(340, 'URONOVA FORTE', F(900, 78), (255, 214, 120))
    ct(440, 'Fără usturime · Fără grija toaletei', F(600, 42), (255, 255, 255))
    im.alpha_composite(p, ((W - p.width) // 2, 540))
    ct(1110, '3 PRODUSE LA 139 LEI', F(900, 82), (255, 255, 255))
    ct(1215, 'Transport gratuit · Plata la livrare', F(600, 44), (255, 230, 190))
    bw, bh, by = 640, 120, 1340
    d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + bh), 60, fill=(233, 30, 75))
    ct(by + 30, 'CUMPĂRĂ ACUM ›', F(900, 54), (255, 255, 255))
    im.convert('RGB').save('build/offer.jpg', quality=93)
offer_card()

# ---- plan: scenes split evenly over each segment ----
plan = []
for i, (txt, sc) in enumerate(SEGS):
    a = T[i][0] if i else 0.0; b = T[i + 1][0] if i + 1 < len(SEGS) else END
    for k, s in enumerate(sc): plan.append([s, a + (b - a) * k / len(sc), (b - a) / len(sc)])
# ---- clips with Ken Burns ----
clips = []
for j, (s, x, d) in enumerate(plan):
    src = 'build/offer.jpg' if s == 'offer' else f'img/{s}.jpg'
    CROP = {'u21': (.07, .10, .93, .90), 'u10': (.12, .25, .86, .98)}
    if s in CROP:
        im = Image.open(src); w, h = im.size; c = CROP[s]; im.crop((int(w * c[0]), int(h * c[1]), int(w * c[2]), int(h * c[3]))).save(f'build/{s}c.jpg', quality=95); src = f'build/{s}c.jpg'
    L = d + (XF if j + 1 < len(plan) else 0)
    n = int(round(L * FPS)); out = f'build/c{j:02d}.mp4'
    mode = j % 4
    if s == 'offer': z, xx, yy = "'1.0+0.03*on/%d'" % n, 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
    elif mode == 0: z, xx, yy = "'1.04+0.10*on/%d'" % n, 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
    elif mode == 1: z, xx, yy = "'1.14-0.10*on/%d'" % n, 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
    elif mode == 2: z, xx, yy = "'1.12'", "(iw-iw/zoom)*(0.15+0.7*on/%d)" % n, 'ih/2-(ih/zoom/2)'
    else: z, xx, yy = "'1.12'", 'iw/2-(iw/zoom/2)', "(ih-ih/zoom)*(0.75-0.5*on/%d)" % n
    if not os.environ.get('REUSE'): run(f'ffmpeg -nostdin -v error -y -loop 1 -i {src} -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,'
        f'zoompan=z={z}:x={xx}:y={yy}:d={n}:s={W}x{H}:fps={FPS},format=yuv420p" -frames:v {n} -c:v libx264 -preset veryfast -crf 19 {out}')
    clips.append((out, L))
# ---- xfade chain ----
ins = ' '.join(f'-i {c}' for c, _ in clips); fc = []; prev = '[0:v]'; off = 0
for k in range(1, len(clips)):
    off += clips[k - 1][1] - XF
    fc.append(f'{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{k}]'); prev = f'[x{k}]'
open('build/xf.txt', 'w').write(';'.join(fc))
if not os.environ.get('REUSE'): run(f'ffmpeg -nostdin -v error -y {ins} -filter_complex_script build/xf.txt -map "{prev}" -c:v libx264 -preset veryfast -crf 19 build/video.mp4')
# ---- captions: 2 lines, top regular / bottom bold, centered (safe zone) ----
A = ["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\n"
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
     "Style: C,Montserrat SemiBold,64,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,0,0,1,4,3,5,70,70,0,1\n\n"
     "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
SRT = []
for i, (txt, sc) in enumerate(SEGS):
    a, b = T[i]; words = txt.split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 6 or (w[-1] in '.?!:;”' and len(cur) >= 3): chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) < 3: chunks[-1] += cur
        else: chunks.append(cur)
    tot = sum(len(' '.join(c)) + 3 for c in chunks); x = a
    for c in chunks:
        dd = (b - a) * (len(' '.join(c)) + 3) / tot; h = (len(c) + 1) // 2
        l1, l2 = ' '.join(c[:h]).upper(), ' '.join(c[h:]).upper()
        y = 1400
        if i == len(SEGS) - 1 and x > plan[-1][1] - 0.05: y = 1560  # over offer card -> lower
        A.append(f'Dialogue: 0,{ats(x)},{ats(x + dd)},C,,0,0,0,,{{\\pos(540,{y})\\fad(60,60)}}{l1}\\N{{\\fnMontserrat Black}}{l2}\n')
        SRT.append((x, x + dd, ' '.join(c))); x += dd
open('build/cap.ass', 'w', encoding='utf-8').write(''.join(A))
# ---- audio: voice + soft music pad ----
vins = ' '.join(f'-i build/v{i}.wav' for i in range(len(SEGS)))
dl = ';'.join(f'[{i}:a]adelay={int(T[i][0]*1000)}|{int(T[i][0]*1000)}[a{i}]' for i in range(len(SEGS)))
pad = (f'aevalsrc=0.05*sin(2*PI*98*t)*(0.6+0.4*sin(2*PI*0.06*t))+0.04*sin(2*PI*146.8*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.03*sin(2*PI*196*t)*(0.5+0.5*sin(2*PI*0.08*t+2))+0.02*sin(2*PI*246.9*t)*(0.5+0.5*sin(2*PI*0.04*t)):s=48000:d={END:.2f},'
       f'lowpass=f=900,volume=0.20,afade=t=in:d=2,afade=t=out:st={END-2.5:.2f}:d=2.5[pad]')
mix = ''.join(f'[a{i}]' for i in range(len(SEGS))) + f'amix=inputs={len(SEGS)}:normalize=0,apad=whole_dur={END:.2f}[v];' + pad + ';[v][pad]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]'
open('build/mix.txt', 'w').write(dl + ';' + mix)
run(f'ffmpeg -nostdin -v error -y {vins} -filter_complex_script build/mix.txt -map "[out]" -ac 2 build/mix.wav')
run(f'ffmpeg -nostdin -v error -y -i build/video.mp4 -i build/mix.wav -vf "ass=build/cap.ass:fontsdir={FONTS}" -map 0:v -map 1:a -t {END:.2f} '
    f'-c:v libx264 -preset veryfast -b:v 4000k -maxrate 5500k -bufsize 11000k -c:a aac -b:a 160k -movflags +faststart out/uronova_poveste.mp4')
with open('out/uronova_poveste.srt', 'w', encoding='utf-8') as fo:
    for k, (a, b, tx) in enumerate(SRT, 1):
        f = lambda t: f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}'
        fo.write(f'{k}\n{f(a)} --> {f(b)}\n{tx}\n\n')
json.dump([[s, round(x, 2), round(d, 2)] for s, x, d in plan], open('out/uronova_cadre.json', 'w'))
print('done', round(dur('out/uronova_poveste.mp4'), 1), 's', len(plan), 'scene')
