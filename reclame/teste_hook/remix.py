# remix.py: hook swap from existing renders, zero new generations.
# usage: python3 remix.py <job-name>
import sys, os, re, subprocess, json
from PIL import Image, ImageDraw, ImageFont
S = '/tmp/claude-0/-home-user-respival/bdfff780-45a4-56ca-8795-09c792ee11a9/scratchpad'
FD = '/home/user/respival/brand/fonts/'
W = 1080
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('out', exist_ok=True); os.makedirs('build', exist_ok=True)

def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}', shell=True))

def snap(proj, key, t):
    """cut point = middle of the voice pause nearest to t"""
    o = subprocess.run(f'ffmpeg -hide_banner -i {S}/{proj}/build/{key}_voice.wav -af silencedetect=n=-35dB:d=0.12 -f null -',
                       shell=True, capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    best = min(zip(s, e), key=lambda p: 0 if p[0] - 0.25 <= t <= p[1] + 0.25 else min(abs(p[0] - t), abs(p[1] - t)))
    return round((best[0] + best[1]) / 2, 3), best

def srt_parse(f):
    out = []
    for b in open(f, encoding='utf-8').read().strip().split('\n\n'):
        l = b.split('\n')
        a, c = [sum(float(x) * m for x, m in zip(re.split('[:,]', p)[:3], (3600, 60, 1))) + int(p[-3:]) / 1000 for p in l[1].split(' --> ')]
        out.append((a, c, '\n'.join(l[2:])))
    return out
def ts(t):
    ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'

MO = lambda s: ImageFont.truetype(FD + 'Montserrat-900.ttf', s)
def card(text, min_lines):
    f = MO(70); tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    words = text.split(); lines = []; cur = []
    for wd in words:
        if tmp.textlength(' '.join(cur + [wd]), font=f) > 900 and cur: lines.append(cur); cur = [wd]
        else: cur.append(wd)
    lines.append(cur)
    n = max(len(lines), min_lines); hgt = 95 * n + 60
    im = Image.new('RGBA', (W, hgt + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((50, 10, W - 50, 10 + hgt), 36, fill=(220, 20, 40, 255))
    y0 = 40 + (n - len(lines)) * 95 / 2
    for i, ln in enumerate(lines):
        t = ' '.join(ln); w = d.textlength(t, font=f); d.text((W / 2 - w / 2, y0 + i * 95), t, font=f, fill=(255, 255, 255))
    return im
def nlines(text):
    f = MO(70); tmp = ImageDraw.Draw(Image.new('RGB', (1, 1))); n = 1; cur = []
    for wd in text.split():
        if tmp.textlength(' '.join(cur + [wd]), font=f) > 900 and cur: n += 1; cur = [wd]
        else: cur.append(wd)
    return n

JOBS = json.load(open('jobs.json'))
name = sys.argv[1]; J = JOBS[name]
parts = []  # (file, a, b, srt)
for p in J['parts']:
    proj, key = p['src'].split('/')
    f = f'{S}/{proj}/out/{key}.mp4'
    a = p['from_exact'] if 'from_exact' in p else (snap(proj, key, p['from'])[0] if p.get('from') else 0.0)
    b = snap(proj, key, p['to'])[0] if p.get('to') else dur(f)
    parts.append((f, a, b, f'{S}/{proj}/out/{key}.srt'))
    print(name, key, round(a, 2), '->', round(b, 2))

# video+audio: trim, short audio fades at splices, concat
inp = ' '.join(f'-i {f}' for f, _, _, _ in parts); fc = []; n = len(parts)
for i, (f, a, b, _) in enumerate(parts):
    d = b - a
    fc.append(f'[{i}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{i}]')
    af = f'[{i}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS'
    if i > 0: af += ',afade=t=in:d=0.04'
    if i < n - 1: af += f',afade=t=out:st={d-0.04:.3f}:d=0.04'
    fc.append(af + f'[a{i}]')
cat = ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vv][aa]'
fc.append(cat)
vout = '[vv]'
extra = ''
if J.get('card'):
    old = nlines(J['card_old'])
    card(J['card'], old).save(f'build/{name}_card.png')
    extra = f' -loop 1 -i build/{name}_card.png'
    fc.append(f'[vv][{n}:v]overlay=x=0:y=250:enable=\'lt(t,5)\'[vc]'); vout = '[vc]'
open(f'build/{name}_fc.txt', 'w').write(';'.join(fc))
run(f'ffmpeg -v error -y {inp}{extra} -filter_complex_script build/{name}_fc.txt -map "{vout}" -map "[aa]" -t {sum(b-a for _,a,b,_ in parts):.3f} '
    f'-c:v libx264 -preset veryfast -b:v 3300k -maxrate 4500k -bufsize 9000k -c:a aac -b:a 160k -movflags +faststart out/{name}.mp4')

# srt
cues = []; off = 0.0
for f, a, b, sf in parts:
    for ca, cb, tx in srt_parse(sf):
        if cb <= a + 0.05 or ca >= b - 0.05: continue
        cues.append((max(ca, a) - a + off, min(cb, b) - a + off, tx))
    off += b - a
with open(f'out/{name}.srt', 'w', encoding='utf-8') as fo:
    for i, (a, b, tx) in enumerate(cues, 1): fo.write(f'{i}\n{ts(a)} --> {ts(b)}\n{tx}\n\n')
run(f'ffmpeg -v error -y -ss 1.2 -i out/{name}.mp4 -frames:v 1 -q:v 3 out/{name}.jpg')
print('done', name, round(dur(f'out/{name}.mp4'), 2), 's')
