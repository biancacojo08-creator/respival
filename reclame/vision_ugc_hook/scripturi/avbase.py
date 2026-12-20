import subprocess, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
TEMPO, GAP = 1.08, 0.22
for i in range(8): run(f'ffmpeg -nostdin -v error -y -i vo/{i}.wav -af "atempo={TEMPO},aresample=48000" build/v{i}.wav')
D = [dur(f'build/v{i}.wav') for i in range(8)]
# avatar timeline (segments 4..7), starts at 0.15
t = 0.15; T = {}
for i in range(4, 8): T[i] = (t, t + D[i]); t += D[i] + GAP
AEND = t + 0.1
# shots: (img, start, end)
def split(a, b, fr): return a + (b - a) * fr
s4, s5, s6, s7 = T[4], T[5], T[6], T[7]
shots = [('a1', 0, split(*s4, .55)), ('a2', split(*s4, .55), s5[0] - .05),
         ('a3', s5[0] - .05, s6[0] - .05),
         ('a4', s6[0] - .05, split(*s6, .33)), ('a5', split(*s6, .33), split(*s6, .68)), ('a6', split(*s6, .68), s7[0] - .05),
         ('a7', s7[0] - .05, AEND)]
clips = []
for k, (im, a, b) in enumerate(shots):
    L = b - a; n = int(round(L * 30)); o = f'build/s{k}.mp4'
    z0, z1 = (1.0, 1.07) if k % 2 == 0 else (1.07, 1.0)
    run(f'ffmpeg -nostdin -v error -y -loop 1 -i img/{im}.jpg -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,'
        f'zoompan=z=\'{z0}+({z1}-{z0})*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih*0.42-(ih/zoom*0.42)\':d={n}:s=1080x1920:fps=30,format=yuv420p" -frames:v {n} -c:v libx264 -preset veryfast -crf 18 {o}')
    clips.append(o)
open('build/list.txt', 'w').write(''.join(f"file '{os.path.basename(c)}'\n" for c in clips))
run('ffmpeg -nostdin -v error -y -f concat -safe 0 -i build/list.txt -c copy build/avbase_v.mp4')
ins = ' '.join(f'-i build/v{i}.wav' for i in range(4, 8))
dl = ';'.join(f'[{j}:a]adelay={int(T[i][0]*1000)}|{int(T[i][0]*1000)}[a{j}]' for j, i in enumerate(range(4, 8)))
run(f'ffmpeg -nostdin -v error -y {ins} -filter_complex "{dl};[a0][a1][a2][a3]amix=inputs=4:normalize=0,apad=whole_dur={AEND:.2f}[o]" -map "[o]" -t {AEND:.2f} -ac 1 -ar 44100 build/avatar_vo.mp3')
run(f'ffmpeg -nostdin -v error -y -i build/avbase_v.mp4 -i build/avatar_vo.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -shortest build/avbase.mp4')
json.dump({'D': D, 'T': T, 'AEND': AEND, 'shots': shots}, open('build/av.json', 'w'))
print(AEND, dur('build/avbase_v.mp4'))
