# make.py: long '30 de zile' ads stitched from existing shots (lib/ + our clips), voice-matched, no A-B-A-B, burned text covered
# usage: python3 make.py <key>
import sys, os, json, subprocess, re, glob
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R)
S = os.path.dirname(R)
FONTS = '/home/user/respival/brand/fonts'
os.makedirs('build', exist_ok=True); os.makedirs('out', exist_ok=True)
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
def ats(t): cs = int(round(t * 100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
def ts(t): ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'

key = sys.argv[1]; P = {'d': 'dia', 'p': 'pro', 'k': 'kid'}[key[0]]
LIB = {s['id']: dict(s, path=f'lib/{s["id"]}.mp4', W=576) for s in json.load(open(f'lib_{P}.json'))}
for f in sorted(glob.glob(f'{S}/' + {'dia': 'diab', 'pro': 'pros', 'kid': 'none'}[P] + '/clip/*.mp4')):
    k = 'C_' + os.path.basename(f)[:-4]; LIB[k] = dict(id=k, path=f, d=dur(f), text=[], W=int(subprocess.check_output(f'ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 {f}', shell=True)))
from scripts import V, KW
J = V[key]; segs = J['segs']
used = [s for g in segs for s in g['shots']]
dup = {s for s in used if used.count(s) > 1}
assert not dup, f'cadre repetate: {dup}'
for s in used: assert s.split('@')[0] in LIB, s

GAP = 0.28
# ---- timeline from voice ----
t = 0.0; T = []
for i, g in enumerate(segs):
    w = f'vo/{key}_{i}.wav'; d = dur(w)
    T.append((t, t + d)); t += d + GAP
END = t + 0.6
# ---- shots ----
plan = []
for i, g in enumerate(segs):
    a = T[i][0]; b = T[i + 1][0] if i + 1 < len(segs) else END
    names = g['shots']; ws = [min(LIB[n.split('@')[0]]['d'], 5.5) for n in names]; tot = sum(ws); x = a
    for n, w in zip(names, ws):
        s = (b - a) * w / tot; plan.append((x, s, n)); x += s
files = []; capy = []
FPS = 30
_OCR = []; OC = json.load(open(f'build/ocr_{key}.json')) if os.path.exists(f'build/ocr_{key}.json') else {}
def slice_text(L, off, span):
    """OCR 5 frames inside the part of the shot actually used (source pixel coords), cached."""
    ck = f'{L["id"]}|{off:.2f}|{span:.2f}'
    if ck not in OC:
        if not _OCR:
            from rapidocr_onnxruntime import RapidOCR; _OCR.append(RapidOCR())
        boxes = []
        for u in (0.03, 0.25, 0.5, 0.75, 0.97):
            jp = f'build/ocr_{key}.jpg'
            run(f'ffmpeg -v error -y -ss {off + span * u:.3f} -i "{L["path"]}" -frames:v 1 {jp}')
            r, _ = _OCR[0](jp)
            for b, txt, scr in (r or []):
                if float(scr) < 0.5: continue
                xs = [q[0] for q in b]; ys = [q[1] for q in b]
                boxes.append([min(xs), min(ys), max(xs), max(ys), txt])
        OC[ck] = boxes; json.dump(OC, open(f'build/ocr_{key}.json', 'w'), ensure_ascii=False)
    return OC[ck]
for j, (x, s, n) in enumerate(plan):
    nf = round((x + s) * FPS) - round(x * FPS); s = nf / FPS
    nm, off = (n.split('@') + ['0'])[:2]; off = float(off); L = LIB[nm]; avail = L['d'] - off
    sc = 1080 / L['W']
    sp = max(1.0, min(s / avail, 1.5))          # slow down a bit if the shot is too short, then hold last frame
    vf = [f'[0:v]trim={off:.3f}:{L["d"]:.3f},setpts=(PTS-STARTPTS)*{sp:.4f},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=6,trim=0:{s:.3f}[b0]']
    k = 0
    import difflib
    def label(b):  # our product's own label (on the box/bottle in hand): keep it visible
        t = re.sub(r'[^A-Z]', '', b[4].upper())
        h, w = b[3] - b[1], b[2] - b[0]
        if re.fullmatch(r'[0-9.,:/ ]+', b[4].strip()) or t in ('GLUCOSE', 'HI', 'AIC', 'A1C', 'RIC', 'MGDL'): return True  # in-scene meter readout
        return (h < 36 and w < 150) or (h < 80 and w < 150 and any(difflib.SequenceMatcher(None, t, x).ratio() > 0.55 for x in ('RESPIVAL', 'NOVENSA', 'SPRAYORAL', 'DIABEXUM', 'PROSTA', 'COMPLEX', 'NOVOKIDS', 'FORTE')))
    span = min(avail, s / sp)
    bx = [b for b in L['text'] + slice_text(L, off, span) if not label(b)]
    # merge boxes into padded rects (frame coords)
    rects = []
    for x0, y0, x1, y1, _ in bx:
        r = [max(0, int(x0 * sc) - 46), max(0, int(y0 * sc) - 24), min(1080, int(x1 * sc) + 46), min(1920, int(y1 * sc) + 24)]
        for q in rects:
            if not (r[2] < q[0] or r[0] > q[2] or r[3] < q[1] - 40 or r[1] > q[3] + 40):
                q[:] = [min(q[0], r[0]), min(q[1], r[1]), max(q[2], r[2]), max(q[3], r[3])]; break
        else: rects.append(r)
    low = [((q[1] + q[3]) / 2) for q in rects if 330 < (q[1] + q[3]) / 2 < 1780]
    capy.append((x, x + s, int(sorted(low)[len(low) // 2]) if low else None))
    for x0, y0, x1, y1 in rects:
        w, h = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
        if w < 8 or h < 8: continue
        vf.append(f'[b{k}]split[m{k}][c{k}];[c{k}]crop={w}:{h}:{x0}:{y0},gblur=sigma=30,hue=s=0,eq=brightness=-0.10[z{k}];[m{k}][z{k}]overlay={x0}:{y0}' + (f',drawbox=x={x0}:y={y0}:w={w}:h={h}:color=0x101010@0.78:t=fill' if 330 < (y0 + y1) / 2 < 1780 else '') + f'[b{k+1}]'); k += 1
    vf.append(f'[b{k}]format=yuv420p[v]')
    out = f'build/{key}_{j:02d}.mp4'
    open(f'build/{key}_{j:02d}.fc', 'w').write(';'.join(vf))
    run(f'ffmpeg -v error -y -i "{L["path"]}" -filter_complex_script build/{key}_{j:02d}.fc -map "[v]" -frames:v {nf} -c:v libx264 -preset veryfast -crf 18 -r 30 {out}')
    files.append(out)
open(f'build/{key}_list.txt', 'w').write(''.join(f"file '{os.path.basename(f)}'\n" for f in files))
run(f'ffmpeg -v error -y -f concat -safe 0 -i build/{key}_list.txt -c copy build/{key}_v.mp4')
# ---- captions (ASS) ----
def kw(wd): core = re.sub(r'[^\wĂÂÎȘȚăâîșț]', '', wd.lower()); return any(core.startswith(k) for k in KW)
A = ["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\n"
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
     "Style: C,Montserrat Black,74,&H00FFFFFF,&H00FFFFFF,&H28101010,&H28101010,0,0,0,0,100,100,0,0,3,18,0,5,60,60,0,1\n"
     "Style: H,Montserrat Black,70,&H00FFFFFF,&H00FFFFFF,&H001C1CD6,&H001C1CD6,0,0,0,0,100,100,0,0,3,22,0,5,90,90,0,1\n"
     "Style: D,Montserrat Black,104,&H0000E1FF,&H00FFFFFF,&H18101010,&H18101010,0,0,0,0,100,100,2,0,3,26,0,5,40,40,0,1\n"
     "Style: X,Montserrat Black,62,&H00FFFFFF,&H00FFFFFF,&H004B9B1F,&H004B9B1F,0,0,0,0,100,100,0,0,3,20,0,5,80,80,0,1\n\n"
     "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
SRT = []; CY = J.get('cap_y', 1330)
A.append(f'Dialogue: 2,{ats(0.05)},{ats(J.get("hook_t", 4.2))},H,,0,0,0,,{{\\pos(540,190)\\fad(0,200)\\t(0,180,\\fscx106\\fscy106)\\t(180,360,\\fscx100\\fscy100)}}{J["hook"]}\n')
for i, g in enumerate(segs):
    a, b = T[i]
    if g.get('badge'):
        A.append(f'Dialogue: 1,{ats(a)},{ats(T[i+1][0] if i + 1 < len(segs) else END)},D,,0,0,0,,{{\\pos(540,190)\\fad(120,120)\\t(0,200,\\fscx112\\fscy112)\\t(200,400,\\fscx100\\fscy100)}}{g["badge"]}\n')
    txt = re.sub(r'<[^>]+>', '', g['t']).split()
    chunks = []; cur = []
    for wd in txt:
        cur.append(wd)
        if len(cur) >= 3 or wd[-1] in '.,?!:;…' and len(cur) >= 2: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    tot = sum(len(' '.join(c)) + 4 for c in chunks); x = a
    for c in chunks:
        d = (b - a) * (len(' '.join(c)) + 4) / tot
        line = ' '.join('{\\c&H00E1FF&}' + w.upper() + '{\\c&HFFFFFF&}' if kw(w) else w.upper() for w in c)
        yy = next((cy for c0, c1, cy in capy if c0 <= x + 0.05 < c1 and cy), CY)
        A.append(f'Dialogue: 0,{ats(x)},{ats(x + d)},C,,0,0,0,,{{\\pos(540,{yy})}}{line}\n')
        SRT.append((x, x + d, ' '.join(c))); x += d
if J.get('cta'):
    A.append(f'Dialogue: 2,{ats(T[-1][0])},{ats(END)},X,,0,0,0,,{{\\pos(540,1640)\\t(0,300,\\fscx108\\fscy108)\\t(300,600,\\fscx100\\fscy100)}}{J["cta"]}\n')
open(f'build/{key}.ass', 'w', encoding='utf-8').write(''.join(A))
# ---- audio: voice + soft pad ----
ins = ' '.join(f'-i vo/{key}_{i}.wav' for i in range(len(segs)))
dl = ';'.join(f'[{i}:a]aresample=48000,adelay={int(T[i][0]*1000)}|{int(T[i][0]*1000)}[a{i}]' for i in range(len(segs)))
pad = (f'aevalsrc=0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.07*t))+0.04*sin(2*PI*164.8*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.03*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.09*t+2)):s=48000:d={END:.2f},'
       f'lowpass=f=900,volume=0.22,afade=t=in:d=2,afade=t=out:st={END-2.5:.2f}:d=2.5[pad]')
mix = ''.join(f'[a{i}]' for i in range(len(segs))) + f'amix=inputs={len(segs)}:normalize=0,apad=whole_dur={END:.2f}[v];' + pad + ';[v][pad]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]'
run(f'ffmpeg -v error -y {ins} -filter_complex "{dl};{mix}" -map "[out]" -ac 2 build/{key}_mix.wav')
run(f'ffmpeg -v error -y -i build/{key}_v.mp4 -i build/{key}_mix.wav -vf "eq=saturation=1.04,ass=build/{key}.ass:fontsdir={FONTS}" -map 0:v -map 1:a -t {END:.2f} '
    f'-c:v libx264 -preset veryfast -b:v 3300k -maxrate 4500k -bufsize 9000k -c:a aac -b:a 160k -movflags +faststart out/{key}.mp4')
with open(f'out/{key}.srt', 'w', encoding='utf-8') as fo:
    for k, (a, b, tx) in enumerate(SRT, 1): fo.write(f'{k}\n{ts(a)} --> {ts(b)}\n{tx}\n\n')
with open(f'out/{key}_cadre.md', 'w', encoding='utf-8') as fo:
    fo.write(f'# {key}\n\n| timp | cadru | voce |\n|---|---|---|\n')
    si = 0
    for x, s, n in plan:
        while si + 1 < len(segs) and x >= T[si + 1][0] - 0.01: si += 1
        fo.write(f'| {x:.1f}-{x+s:.1f} | {n} | {segs[si]["t"][:60]} |\n')
run(f'ffmpeg -v error -y -ss 1.0 -i out/{key}.mp4 -frames:v 1 -q:v 3 out/{key}.jpg')
print('done', key, round(dur(f'out/{key}.mp4'), 1), 's', len(plan), 'cadre unice')
