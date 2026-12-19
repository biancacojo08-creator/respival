import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B=sys.argv[1]; V=B+'/v'; FD='/home/user/respival/brand/fonts/'
F=lambda n,s: ImageFont.truetype(FD+n+'.ttf',s)
W,H,FPS=1080,1920,30; END=25.6; XF=0.4
def run(c): subprocess.run(c,shell=True,check=True)
SC=[('s4',0,4.7,.58),('s2',4.7,11.6,.5),('s3',11.6,15.1,.56),('s1',15.1,19.1,.47),('s5',19.1,END,.45)]
clips=[]
for k,(n,a,b,fx) in enumerate(SC):
    im=Image.open(f'{B}/img/{n}.jpg').convert('RGB'); cw=int(im.height*9/16); x=int(min(max(fx*im.width-cw/2,0),im.width-cw))
    im.crop((x,0,x+cw,im.height)).resize((2160,3840),Image.LANCZOS).save(f'{V}/{n}.jpg',quality=94)
    L=b-a+(XF if k<len(SC)-1 else 0); nfr=int(round(L*FPS))
    z="'1.0+0.08*on/%d'"%nfr if k%2==0 else "'1.09-0.08*on/%d'"%nfr
    run(f'ffmpeg -nostdin -v error -y -loop 1 -i {V}/{n}.jpg -vf "zoompan=z={z}:x=iw/2-(iw/zoom/2):y=ih/2-(ih/zoom/2):d={nfr}:s={W}x{H}:fps={FPS},format=yuv420p" -frames:v {nfr} -c:v libx264 -preset veryfast -crf 18 {V}/c{k}.mp4')
    clips.append((f'{V}/c{k}.mp4',L))
ins=' '.join(f'-i {c}' for c,_ in clips); fc=[]; prev='[0:v]'; off=0
for k in range(1,len(clips)):
    off+=clips[k-1][1]-XF; fc.append(f'{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{k}]'); prev=f'[x{k}]'
run(f'ffmpeg -nostdin -v error -y {ins} -filter_complex "{";".join(fc)}" -map "{prev}" -c:v libx264 -preset veryfast -crf 18 {V}/base.mp4')
# snow tile (2 stacked tiles for seamless scroll)
random.seed(3); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t)
for _ in range(140):
    x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(1.5,6); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(100,230)))
t=t.filter(ImageFilter.GaussianBlur(0.9)); s=Image.new('RGBA',(W,2*H)); s.alpha_composite(t,(0,0)); s.alpha_composite(t,(0,H)); s.save(f'{V}/snow.png')
# end card overlay (price)
o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
cx,cy,r=780,560,150
d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(200,22,45,245)); d.ellipse((cx-r+12,cy-r+12,cx+r-12,cy+r-12),outline=(255,220,150),width=4)
f=F('Montserrat-600',38); d.text((cx,cy-72),'201,99 lei',font=f,fill=(255,215,215),anchor='mm'); tw=d.textlength('201,99 lei',font=f); d.line((cx-tw/2,cy-70,cx+tw/2,cy-70),fill='white',width=4)
d.text((cx,cy+4),'129,99',font=F('BarlowCondensed-800',108),fill='white',anchor='mm'); d.text((cx,cy+74),'LEI',font=F('Montserrat-800',38),fill=(246,206,120),anchor='mm')
bw,bh,by=700,120,1500; d.rounded_rectangle(((W-bw)/2,by,(W+bw)/2,by+bh),60,fill=(200,22,45,250))
d.text((W/2,by+bh/2+2),'COMANDĂ ACUM ›',font=F('Montserrat-900',54),fill='white',anchor='mm')
o.save(f'{V}/card.png')
# captions
def ts(x): cs=int(round(x*100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
CAP=[(2.2,4.45,'Ia-i ceva ce o să poarte','în fiecare zi.'),(4.8,8.0,'Brățara MINI LOVE,','din argint 925,'),(8.0,11.3,'cu cristale','și o inimă roz.'),
     (11.75,14.8,'Delicată, strălucitoare,','cu mărime reglabilă.'),(15.18,18.65,'Vine în cutie de catifea,','gata de dăruit.'),
     (19.07,21.7,'Acum la doar','129,99 lei.'),(22.22,24.6,'Comand-o acum,','ca s-o găsească sub brad.')]
A=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
   "Style: C,Montserrat SemiBold,62,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,0,0,1,4,3,5,60,60,0,1\n"
   "Style: Hk,Barlow Condensed ExtraBold,118,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,0,0,0,0,100,100,0,0,1,6,4,5,40,40,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
A.append(f"Dialogue: 1,{ts(0)},{ts(4.6)},Hk,,0,0,0,,{{\\pos(540,430)\\fscx112\\fscy112\\t(0,300,\\fscx100\\fscy100)}}NU ȘTII CE SĂ-I IEI\\N{{\\c&H78CEF6&}}DE CRĂCIUN?\n")
for a,b,l1,l2 in CAP:
    y=1700 if a>19 else 1440
    if a>19: y=860
    A.append(f"Dialogue: 0,{ts(a)},{ts(b)},C,,0,0,0,,{{\\pos(540,{y})\\fad(80,80)}}{l1.upper()}\\N{{\\fnMontserrat Black\\c&H78CEF6&}}{l2.upper()}\n")
open(f'{V}/cap.ass','w').write(''.join(A))
with open(f'{B}/out/bratara_craciun_video.srt','w') as fo:
    sf=lambda x: f'{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}'
    allc=[(0,1.72,'Nu știi ce să-i iei de Crăciun?')]+[(a,b,f'{l1} {l2}') for a,b,l1,l2 in CAP]
    for i,(a,b,tx) in enumerate(allc,1): fo.write(f'{i}\n{sf(a)} --> {sf(b)}\n{tx}\n\n')
# music: soft pad + bell arpeggio
pad=(f"aevalsrc='0.05*sin(2*PI*196*t)*(0.6+0.4*sin(2*PI*0.07*t))+0.04*sin(2*PI*246.9*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.035*sin(2*PI*293.7*t)*(0.5+0.5*sin(2*PI*0.08*t+2))"
     f"+0.05*sin(2*PI*(784+196*floor(mod(t*2,4)))*t)*exp(-6*mod(t,0.5))':s=48000:d={END}")
run(f'ffmpeg -nostdin -v error -y -f lavfi -i "{pad}" -i {B}/vo.wav -filter_complex "[0:a]lowpass=f=3000,volume=0.28,afade=t=in:d=1.5,afade=t=out:st={END-2}:d=2[m];[1:a]adelay=0|0,volume=1.0[v];[v][m]amix=inputs=2:normalize=0:duration=first,apad=whole_dur={END},alimiter=limit=0.95[out]" -map "[out]" -ac 2 {V}/mix.wav')
run(f'ffmpeg -nostdin -v error -y -i {V}/base.mp4 -loop 1 -i {V}/snow.png -loop 1 -i {V}/card.png -i {V}/mix.wav -filter_complex '
    f'"[1:v]format=rgba,crop={W}:{H}:0:\'{H}-mod(t*120\\,{H})\'[sn];[0:v][sn]overlay=0:0:shortest=1[a];[2:v]format=rgba,fade=t=in:st=19.2:d=0.5:alpha=1[cd];[a][cd]overlay=0:0:enable=\'gte(t,19.2)\'[b];[b]ass={V}/cap.ass:fontsdir={FD}[v]" '
    f'-map "[v]" -map 3:a -t {END} -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {B}/out/bratara_craciun_video.mp4')
print('ok')
