# pshort.py: ~50 s prostate shorts from the 3-min VSLs (animation) + existing realistic hepato clips. 0 new generations.
# usage: python3 pshort.py <name>
import sys, os, subprocess, json
S = '/tmp/claude-0/-home-user-respival/bdfff780-45a4-56ca-8795-09c792ee11a9/scratchpad'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('out', exist_ok=True); os.makedirs('build', exist_ok=True)
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}', shell=True))
def tt(p): return int(p[:2]) * 3600 + int(p[3:5]) * 60 + int(p[6:8]) + int(p[9:]) / 1000
def srt(f):
    o = []
    for b in open(f, encoding='utf-8').read().strip().split('\n\n'):
        l = b.split('\n'); a, c = l[1].split(' --> '); o.append((tt(a), tt(c), ' '.join(l[2:])))
    return o
def ts(t): ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def ats(t): cs = int(round(t * 100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'

# segment times [start, end] in each 3-min VSL (from srt alignment)
SEG = {
 'prosta_noapte': {0: (0.0, 6.7), 1: (6.7, 17.5), 3: (28.31, 42.02), 9: (130.77, 140.89), 12: (168.65, 176.94)},
 'prosta_tir':    {0: (0.0, 7.8), 1: (7.8, 21.72), 3: (33.05, 44.69), 9: (130.74, 143.16), 12: (170.58, 176.94)},
 'prosta_sotia':  {0: (0.0, 6.54), 1: (6.54, 17.45), 3: (27.92, 41.59), 9: (123.73, 137.2), 12: (168.73, 176.87)},
}
H = f'{S}/hep/clip'
JOBS = {
 'prosta_scurt_noapte': ('prosta_noapte', [(0, None), (1, ['a_remote', 'a_couch_sleep', 'a_mirror', 'a_counter', 'a_phone640']),
                          (3, ['a_mirror@2.6', 'a_ladder_yawn', 'a_shrug', 'a_stairs', 'a_phone640@2.6', 'a_sunday_nap']), (9, None), (12, None)]),
 'prosta_scurt_tir':    ('prosta_tir', [(0, None), (1, ['a_car_sigh', 'a_coffees', 'a_car_sigh@2.6', 'a_stairs', 'a_mirror', 'a_coffees@2.6']),
                          (3, ['a_counter', 'a_shrug', 'a_mirror@2.6', 'a_ladder_yawn', 'a_phone640']), (9, None), (12, None)]),
 'prosta_scurt_sotia':  ('prosta_sotia', [(0, None), (1, ['b_window_think', 'b_husband_keys', 'b_kitchen_coffee', 'b_window_snow', 'b_husband_keys@2.6']),
                          (3, ['b_park', 'b_window_think@2.6', 'b_kitchen_coffee@2.6', 'b_office_tired', 'b_park@2.6', 'b_window_snow@2.6']), (9, None), (12, None)]),
}
ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Montserrat Black,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
name = sys.argv[1]; key, parts = JOBS[name]
src = f'{S}/pros/out/{key}.mp4'; cues = srt(f'{S}/pros/out/{key}.srt')
files = []
for pi, (si, clips) in enumerate(parts):
    a, b = SEG[key][si]; d = b - a; out = f'build/{name}_{pi}.mp4'
    if clips is None:
        run(f'ffmpeg -v error -y -ss {a:.3f} -i {src} -t {d:.3f} -vf fps=30,format=yuv420p -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -ac 2 {out}')
    else:
        n = len(clips); sd = d / n; ins = []; fc = []
        for i, c in enumerate(clips):
            nm, st = (c.split('@') + ['0.3'])[:2]
            ins.append(f'-ss {float(st):.2f} -t {sd+0.1:.3f} -i {H}/{nm}.mp4')
            fc.append(f'[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,trim=0:{sd:.3f},setpts=PTS-STARTPTS,eq=saturation=0.9[v{i}]')
        fc.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[cv]')
        with open(f'build/{name}_{pi}.ass', 'w', encoding='utf-8') as fo:
            fo.write(ASS_HEAD)
            for ca, cb, tx in cues:
                if cb <= a + 0.05 or ca >= b - 0.05: continue
                fo.write(f'Dialogue: 0,{ats(max(ca,a)-a)},{ats(min(cb,b)-a)},C,,0,0,0,,{tx.upper()}\n')
        fc.append(f"[cv]ass=build/{name}_{pi}.ass:fontsdir=/home/user/respival/brand/fonts[vo]")
        open(f'build/{name}_{pi}_fc.txt', 'w').write(';'.join(fc))
        run(f'ffmpeg -v error -y {" ".join(ins)} -ss {a:.3f} -t {d:.3f} -i {src} -filter_complex_script build/{name}_{pi}_fc.txt '
            f'-map "[vo]" -map {n}:a -t {d:.3f} -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -ar 48000 -ac 2 {out}')
    files.append((out, a, b))
# concat with short audio fades
inp = ' '.join(f'-i {f}' for f, _, _ in files); fc = []; n = len(files)
for i, (f, a, b) in enumerate(files):
    d = dur(f); af = f'[{i}:a]asetpts=PTS-STARTPTS'
    if i: af += ',afade=t=in:d=0.04'
    if i < n - 1: af += f',afade=t=out:st={d-0.05:.3f}:d=0.04'
    fc.append(f'[{i}:v]setpts=PTS-STARTPTS[v{i}]'); fc.append(af + f'[a{i}]')
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vv][aa]')
open(f'build/{name}_fc.txt', 'w').write(';'.join(fc))
run(f'ffmpeg -v error -y {inp} -filter_complex_script build/{name}_fc.txt -map "[vv]" -map "[aa]" -c:v libx264 -preset veryfast -b:v 3300k -maxrate 4500k -bufsize 9000k -c:a aac -b:a 160k -movflags +faststart out/{name}.mp4')
off = 0.0; k = 1
with open(f'out/{name}.srt', 'w', encoding='utf-8') as fo:
    for f, a, b in files:
        for ca, cb, tx in cues:
            if cb <= a + 0.05 or ca >= b - 0.05: continue
            fo.write(f'{k}\n{ts(max(ca,a)-a+off)} --> {ts(min(cb,b)-a+off)}\n{tx}\n\n'); k += 1
        off += dur(f)
run(f'ffmpeg -v error -y -ss 1.2 -i out/{name}.mp4 -frames:v 1 -q:v 3 out/{name}.jpg')
print('done', name, round(dur(f'out/{name}.mp4'), 1), 's')
