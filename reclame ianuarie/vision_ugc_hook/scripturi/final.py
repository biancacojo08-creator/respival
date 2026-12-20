import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
def ats(t): cs = int(round(t * 100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
FONTS = '/home/user/respival/brand/fonts'; W, H = 1080, 1920
HOOK = '/root/.claude/uploads/bdfff780-45a4-56ca-8795-09c792ee11a9/a961e7d3-WhatsApp_Video_2026-12-09_at_17.17.26_1.mp4'
TXT = ["Dacă și tu stai așa în fiecare noapte... trebuie să asculți asta până nu e prea târziu.",
 "Ți se pare că problemele de vedere sunt normale? Că toți în jur poartă ochelari?",
 "Ei bine... nu sunt.",
 "Nu e normal să nu mai vezi bine la 20 de ani, iar asta se întâmplă din cauza ecranelor, a luminii albastre și a timpului prelungit în fața ecranelor.",
 "Dacă ai deja probleme, nu e nimic, soluția este foarte simplă: Vision Elite Plus.",
 "Sunt capsule cu beta-caroten, pe care corpul le transformă în vitamina A, care ajunge la ochi.",
 "Vederea începe ușor, ușor să se îmbunătățească, iar ochii nu te mai ustură, nu îți mai fuge imaginea și nu mai vezi luminile seara difuze.",
 "Eu îți zic din experiență, e un produs natural, fabricat în România, extrem de bun."]
av = json.load(open('build/av.json')); D = av['D']; AEND = av['AEND']
GAP = 0.22
# hook timeline
t = 0.15; T = []
for i in range(4): T.append((t, t + D[i])); t += D[i] + GAP
HEND = t + 0.1
for i in range(4, 8): a, b = av['T'][str(i)]; T.append((HEND + a, HEND + b))
CARD = 2.8; END = HEND + AEND + CARD
# hook video stretched to HEND, English words covered
f = HEND / dur(HOOK)
run(f'ffmpeg -nostdin -v error -y -i {HOOK} -filter_complex "[0:v]setpts={f:.4f}*PTS,fps=30,scale=1080:1920,setsar=1,split[a][b];[b]crop=1080:200:0:1400,boxblur=30:3[bl];[a][bl]overlay=0:1400,format=yuv420p" -an -t {HEND:.3f} -c:v libx264 -preset veryfast -crf 18 build/hook.mp4')
# avatar lipsync scaled
a5s, a5e = av['shots'][4][1], av['shots'][4][2]
run(f'ffmpeg -nostdin -v error -y -i build/lipsync.mp4 -i build/s4.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30[m];[1:v]setpts=PTS+{a5s:.3f}/TB[o];[m][o]overlay=0:0:enable=\'between(t,{a5s:.3f},{a5e:.3f})\',format=yuv420p" -an -t {AEND:.3f} -c:v libx264 -preset veryfast -crf 18 build/av.mp4')
# offer card
bg = Image.open('img/a7.jpg').convert('RGB').resize((W, H)).filter(ImageFilter.GaussianBlur(16))
im = Image.blend(bg, Image.new('RGB', (W, H), (8, 20, 40)), 0.6).convert('RGBA'); d = ImageDraw.Draw(im)
F = lambda w, s: ImageFont.truetype(f'{FONTS}/Montserrat-{w}.ttf', s)
def ct(y, s, f, c): d.text((W / 2 - d.textlength(s, font=f) / 2, y), s, font=f, fill=c)
p = Image.open('../xmas/cut2/Vision_Elite.png').convert('RGBA'); p = p.resize((int(560 * p.width / p.height), 560), Image.LANCZOS)
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((190, 520, 890, 1120), fill=(120, 190, 255, 110)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(80)))
ct(330, 'VISION ELITE+', F(900, 80), (120, 200, 255)); ct(430, 'Vedere clară · Ochi odihniți', F(600, 42), (255, 255, 255))
im.alpha_composite(p, ((W - p.width) // 2, 530))
ct(1120, '100% NATURAL', F(900, 82), (255, 255, 255)); ct(1225, 'Fabricat în România · Plata la livrare', F(600, 44), (200, 225, 255))
bw, bh, by = 640, 120, 1350; d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + bh), 60, fill=(233, 30, 75)); ct(by + 30, 'CUMPĂRĂ ACUM ›', F(900, 54), (255, 255, 255))
im.convert('RGB').save('build/card.jpg', quality=93)
n = int(CARD * 30)
run(f'ffmpeg -nostdin -v error -y -loop 1 -i build/card.jpg -vf "zoompan=z=\'1.0+0.03*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={n}:s=1080x1920:fps=30,format=yuv420p" -frames:v {n} -c:v libx264 -preset veryfast -crf 18 build/card.mp4')
# join: hard cut hook->avatar (UGC), short fade avatar->card
run(f'ffmpeg -nostdin -v error -y -i build/hook.mp4 -i build/av.mp4 -i build/card.mp4 -filter_complex "[0:v][1:v]concat=n=2:v=1,settb=AVTB,fps=30[x];[2:v]settb=AVTB,fps=30[c];[x][c]xfade=transition=fade:duration=0.3:offset={HEND+AEND-0.3:.3f}[v]" -map "[v]" -c:v libx264 -preset veryfast -crf 18 build/video.mp4')
END = dur('build/video.mp4')
# captions
A = ["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\n"
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
     "Style: C,Montserrat SemiBold,64,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,0,0,1,4,3,5,70,70,0,1\n\n"
     "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
SRT = []
for i, txt in enumerate(TXT):
    a, b = T[i]; words = txt.split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 6 or (w[-1] in '.?!:,' and len(cur) >= 3): chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) < 3: chunks[-1] += cur
        else: chunks.append(cur)
    tot = sum(len(' '.join(c)) + 3 for c in chunks); x = a
    for c in chunks:
        dd = (b - a) * (len(' '.join(c)) + 3) / tot; h = (len(c) + 1) // 2
        l1, l2 = ' '.join(c[:h]).upper(), ' '.join(c[h:]).upper()
        y = 1480 if i < 4 else 1420
        A.append(f'Dialogue: 0,{ats(x)},{ats(x + dd)},C,,0,0,0,,{{\\pos(540,{y})\\fad(60,60)}}{l1}\\N{{\\fnMontserrat Black}}{l2}\n')
        SRT.append((x, x + dd, ' '.join(c))); x += dd
open('build/cap.ass', 'w', encoding='utf-8').write(''.join(A))
# audio
ins = ' '.join(f'-i build/v{i}.wav' for i in range(8))
dl = ';'.join(f'[{i}:a]adelay={int(T[i][0]*1000)}|{int(T[i][0]*1000)}[a{i}]' for i in range(8))
pad = (f'aevalsrc=0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.06*t))+0.04*sin(2*PI*164.8*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.03*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.08*t+2))+0.02*sin(2*PI*277.2*t)*(0.5+0.5*sin(2*PI*0.04*t)):s=48000:d={END:.2f},'
       f'lowpass=f=900,volume=0.18,afade=t=in:d=1.5,afade=t=out:st={END-2:.2f}:d=2[pad]')
mix = ''.join(f'[a{i}]' for i in range(8)) + f'amix=inputs=8:normalize=0,apad=whole_dur={END:.2f}[v];' + pad + ';[v][pad]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]'
open('build/mix.txt', 'w').write(dl + ';' + mix)
run(f'ffmpeg -nostdin -v error -y {ins} -filter_complex_script build/mix.txt -map "[out]" -ac 2 build/mix.wav')
os.makedirs('out', exist_ok=True)
run(f'ffmpeg -nostdin -v error -y -i build/video.mp4 -i build/mix.wav -vf "ass=build/cap.ass:fontsdir={FONTS}" -map 0:v -map 1:a -t {END:.2f} -c:v libx264 -preset veryfast -b:v 4500k -maxrate 6000k -bufsize 12000k -c:a aac -b:a 160k -movflags +faststart out/vision_ugc_hook.mp4')
with open('out/vision_ugc_hook.srt', 'w', encoding='utf-8') as fo:
    for k, (a, b, tx) in enumerate(SRT, 1):
        fm = lambda t: f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}'
        fo.write(f'{k}\n{fm(a)} --> {fm(b)}\n{tx}\n\n')
print('done', HEND, END)
