import re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D=sys.argv[1]; FD='/home/user/respival/brand/fonts/'
chunks=[
 (0.0,6.62,"Dacă dimineața ai glicemia mare, deși n-ai mâncat nimic de aseară, ascultă-mă 30 de secunde. Nu e vina ta."),
 (6.62,13.22,"Între 3 și 8 dimineața, ficatul eliberează zahăr în sânge, iar corpul nu mai face față ca la 30 de ani."),
 (13.5,15.68,"Ce poți face? Trei lucruri."),
 (15.88,21.88,"O plimbare de 10 minute după cină, mai puțină pâine albă seara și un sprijin natural."),
 (22.1,29.36,"Eu îl recomand pe ăsta: Diabexum Forte. Ingrediente naturale care susțin echilibrul glicemic. Fabricat în România."),
 (29.52,34.75,"Acum e în oferta 3 la 139 de lei, cu transport gratuit. Linkul e mai jos."),
]
KEY={'glicemia','mare','vina','ficatul','zahăr','30','trei','10','plimbare','pâine','albă','natural.','diabexum','forte.','naturale','românia.','139','gratuit.','3'}
HOOK_END=2.9
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
ev=[]; srt=[]
for a,b,txt in chunks:
    words=txt.split()
    phr=[];cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=4 or re.search(r'[.?!:,]$',w) and len(cur)>=2:
            phr.append(cur);cur=[]
    if cur:
        if phr and len(cur)==1: phr[-1]+=cur
        else: phr.append(cur)
    tot=sum(len(' '.join(p)) for p in phr); t=a
    for p in phr:
        d=(b-a)*len(' '.join(p))/tot; s,e=t,t+d; t=e
        srt.append((s,e,' '.join(p)))
        if e<=HOOK_END: continue
        s=max(s,HOOK_END)
        out=' '.join(('{\\c&H00D7FF&}'+w+'{\\c&HFFFFFF&}') if w.lower().strip(',?:') in KEY or w.lower() in KEY else w for w in p)
        if e>29.5: continue  # offer card covers end
        ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\pos(540,1470)\\fad(60,40)}}{out}")
hook=["Dialogue: 1,0:00:00.00,0:00:02.90,Hook,,0,0,0,,{\\pos(540,1395)\\fscx115\\fscy115\\t(0,250,\\fscx100\\fscy100)}GLICEMIA MARE",
      "Dialogue: 1,0:00:00.00,0:00:02.90,Hook2,,0,0,0,,{\\pos(540,1520)\\fad(150,0)}DIMINEAȚA, PE NEMÂNCATE?"]
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat Black,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,6,2,5,60,60,0,1
Style: Hook,Montserrat Black,112,&H0000D7FF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,8,3,5,40,40,0,1
Style: Hook2,Montserrat Black,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,6,2,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(hook+ev)+"\n"
open(D+'/subs.ass','w').write(ass)
def st(t):
    return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round((t%1)*1000)):03d}"
open(D+'/subs.srt','w').write(''.join(f"{i+1}\n{st(s)} --> {st(e)}\n{x}\n\n" for i,(s,e,x) in enumerate(srt)))
# offer card 1080x1920 transparent, card band y 1330-1630
W=1080; im=Image.new('RGBA',(W,1920),(0,0,0,0)); dr=ImageDraw.Draw(im)
x0,y0,x1,y1=60,1330,1020,1625
dr.rounded_rectangle((x0,y0,x1,y1),40,fill=(255,255,255,240))
p=Image.open('/tmp/claude-0/-home-user-respival/bdfff780-45a4-56ca-8795-09c792ee11a9/scratchpad/xmas/cut2/Diabexum_Forte.png').convert('RGBA')
h=265; p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS); im.alpha_composite(p,(x0+40,y0+15))
F=lambda w,s: ImageFont.truetype(FD+f'Montserrat-{w}.ttf',s)
tx=x0+40+p.width+40
dr.text((tx,y0+28),"DIABEXUM FORTE",font=F(800,40),fill=(20,45,110))
dr.text((tx,y0+80),"3 la 139 lei",font=F(900,84),fill=(200,20,40))
dr.text((tx,y0+180),"Transport gratuit",font=F(800,40),fill=(20,20,20))
dr.text((tx,y0+230),"100% natural · fabricat în România",font=F(600,25),fill=(80,80,80))
im.save(D+'/card.png')
