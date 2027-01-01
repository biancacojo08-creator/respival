import cv2,numpy as np,json,sys,subprocess,math,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
FT='/home/user/respival/brand/fonts/'
XF=next(p for p in sorted(glob.glob(FT+'*')) if 'montserrat' in p.lower() and '900' in p); BF=next(p for p in sorted(glob.glob(FT+'*')) if 'montserrat' in p.lower() and '800' in p)
@lru_cache(None)
def F(p,s): return ImageFont.truetype(p,s)
END=79.0
TEAL=(0,122,140);RED=(214,36,48);GREEN=(22,140,70);WH=(255,255,255)
R=(40,30,255);G=(110,230,90);B=(255,190,120)
# t, sursa, z0,z1, cx,cy, banner y, optiuni
S=[
(0.00,'hook.mp4',1.0,1.05,.5,.5,930,dict(m=[(0,0),(1.77,1.7)],c=RED)),
(1.77,'hook.mp4',1.30,1.42,.52,.30,1085,dict(m=[(1.77,1.7),(3.65,3.6)],c=RED)),
(3.65,'birou2.jpg',1.0,1.12,.56,.35,860,dict(gl=(.57,.64,.13,R),tr=1)),
(6.29,'cafea.jpg',1.22,1.0,.70,.40,905,dict(gl=(.68,.63,.10,B),tr=1)),
(9.20,'split.mp4',1.0,1.16,.48,.50,560,dict(m=[(9.2,0),(12.61,1.25)],tr=1)),
(12.61,'split.mp4',1.9,2.05,.46,.53,430,dict(m=[(12.61,1.25),(13.48,1.4)])),
(13.48,'birou.jpg',1.0,1.10,.55,.45,900,dict(gl=(.57,.64,.13,R),tr=1)),
(16.05,'birou.jpg',1.95,2.15,.60,.64,560,dict(gl=(.57,.64,.13,R))),
(17.69,'birou2.jpg',1.32,1.40,.57,.30,1070,dict()),
(19.70,'split.mp4',1.18,1.3,.48,.53,520,dict(m=[(19.7,1.0),(21.8,2.0),(23.88,2.9)],tr=1)),
(23.88,'split.mp4',1.55,1.68,.47,.545,470,dict(m=[(23.88,2.6),(25.1,3.3),(25.7,4.1),(26.45,4.7)])),
(26.45,'tel.jpg',1.0,1.08,.6,.45,850,dict(gl=(.695,.515,.18,R),tr=1)),
(28.86,'tel.jpg',1.25,1.31,.70,.27,1080,dict()),
(30.34,'apa.jpg',1.0,1.18,.5,.48,1100,dict(bob=1,tr=1)),
(33.48,'perete.jpg',1.0,1.12,.48,.42,1000,dict(gl=(.5,.50,.16,R),tr=1)),
(36.46,'perete.jpg',1.65,1.85,.45,.36,440,dict(sh=5)),
(39.13,'fuga.jpg',1.0,1.28,.60,.36,800,dict(sh=14,gl=(.63,.515,.11,R),tr=1)),
(40.96,'hook.mp4',1.55,1.62,.62,.60,520,dict(m=[(40.96,1.8),(42.55,3.2)],c=RED,tr=1)),
(42.55,'hook.mp4',1.15,1.25,.56,.40,1040,dict(m=[(42.55,3.2),(43.49,4.2)],c=RED,sh=5)),
(43.49,'refuz.jpg',1.0,1.04,.55,.45,780,dict(gl=(.70,.61,.11,R),tr=1)),
(44.66,'refuz.jpg',1.04,1.14,.55,.45,780,dict(bw=1,c=RED)),
(47.11,'robinet.jpg',1.0,1.08,.52,.50,185,dict(tr=1)),
(50.72,'verde.jpg',1.0,1.05,.5,.5,1050,dict(cal=1,tr=1,c=GREEN)),
(53.29,'cafea.jpg',1.75,1.95,.70,.60,470,dict(gl=(.68,.63,.13,G),c=GREEN,tr=1)),
(55.43,'verde.jpg',1.0,1.10,.60,.45,1065,dict(gl=(.625,.627,.12,G),c=GREEN,tr=1)),
(57.10,'masa.jpg',1.0,1.06,.5,.5,1560,dict(bot=(540,1000,640,930),c=GREEN,tr=1)),
(59.74,'masa.jpg',1.30,1.40,.22,.62,1670,dict(bot=(700,1040,720,1040),c=GREEN)),
(61.83,'masa.jpg',1.6,1.72,.92,.58,1600,dict(bot=(340,960,560,900),c=GREEN,tr=1)),
(64.59,'cabinet.jpg',1.0,1.15,.55,.38,1330,dict(gl=(.58,.66,.12,R),c=RED,tr=1)),
(68.93,'masa.jpg',1.0,1.04,.5,.5,150,dict(bot=(540,665,620,830),tr=1)),
(76.96,'fuga.jpg',1.05,1.16,.60,.34,930,dict(sh=8,tr=1)),
]
DOC_OUT=56.95
class Src:
    def __init__(s,p): s.c=cv2.VideoCapture(p);s.f=s.c.get(5);s.n=int(s.c.get(7));s.pos=-1;s.last=None
    def at(s,t):
        k=max(0,min(s.n-1,int(t*s.f+1e-3)))
        if k==s.pos:return s.last
        if k<s.pos or k-s.pos>40 or s.pos<0: s.c.set(cv2.CAP_PROP_POS_FRAMES,k);s.pos=k-1
        while s.pos<k:
            ok,f=s.c.read();s.pos+=1
            if ok:s.last=f
        return s.last
_s={}
def src(p,tag=''):
    if (p,tag) not in _s:_s[p,tag]=Src(p)
    return _s[p,tag]
@lru_cache(None)
def still(p): return cv2.imread(p)
def eo(x): x=min(1,max(0,x));return 1-(1-x)**3
def back(x): x=min(1,max(0,x));c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
def mkbottle():
    im=cv2.imread('/home/user/respival/Novensa UroNova Forte Supplement Bottle.png');h,w=im.shape[:2]
    mi=im.min(2); m=np.zeros((h+2,w+2),np.uint8); g=im.copy()
    cand=((mi>=247)).astype(np.uint8); cand[[0,-1]]=1
    n,l=cv2.connectedComponents(cand,connectivity=4); bg=(l==l[2,2])|(l==l[2,w-3])
    fg=(~bg).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    c,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); a=np.zeros((h,w),np.uint8);cv2.drawContours(a,[c],-1,255,-1)
    a=cv2.erode(a,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(0,0),1.0); x,y,ww,hh=cv2.boundingRect(c)
    return Image.fromarray(np.dstack([im[...,::-1],a])[y:y+hh,x:x+ww],'RGBA')
BOT=mkbottle()
@lru_cache(8)
def botl(w,h):
    k=min(w/BOT.width,h/BOT.height);b=BOT.resize((round(BOT.width*k),round(BOT.height*k)),Image.LANCZOS)
    sh=Image.new('RGBA',(b.width+200,140),(0,0,0,0));ImageDraw.Draw(sh).ellipse((70,40,b.width+130,100),fill=(50,25,10,170));return b,sh.filter(ImageFilter.GaussianBlur(18))
def frame(i,t,tag=''):
    t0,p,z0,z1,cx,cy,by,o=S[i];e=S[i+1][0] if i+1<len(S) else END;u=t-t0;q=min(1.1,u/(e-t0))
    if p.endswith('.mp4'): ks=o['m'];f=src(p,tag).at(float(np.interp(t,[a for a,_ in ks],[b for _,b in ks])))
    else: f=still(p)
    h,w=f.shape[:2];z=(z0+(z1-z0)*q)*(1+.05*math.exp(-u/.09));ch=min(h,w*H/W)/z;cw=ch*W/H
    dx=dy=0
    if 'sh' in o: dx=o['sh']*math.sin(t*23)/z;dy=o['sh']*abs(math.sin(t*13))/z
    if 'bob' in o: dy=5*math.sin(t*2.4)
    x=np.clip(cx*w-cw/2+dx,0,w-cw);y=np.clip(cy*h-ch/2+dy,0,h-ch);k=W/cw
    f=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    s=.55 if k<2 else .8;f=cv2.addWeighted(f,1+s,cv2.GaussianBlur(f,(0,0),1.6*k/1.4),-s,0)
    if 'gl' in o:
        gx,gy,gr,col=o['gl'];X=(gx*w-x)*k;Y=(gy*h-y)*k;r=gr*w*k*(1.05+.12*math.sin(t*7))
        g=np.exp(-((xx-X)**2+(yy-Y)**2)/(r*r))*(.30+.24*math.sin(t*7));g=cv2.resize(g,(W,H))[...,None]
        f=np.clip(f+g*np.float32(col)*.75,0,255).astype(np.uint8)
    if o.get('bw'):
        f=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=(f*.86).astype(np.uint8);L=f.copy()
        for n,(a,b) in enumerate([((150,850),(620,1230)),((620,850),(150,1230))]):
            v=eo((u-.25-.22*n)/.2)
            if v>0:cv2.line(L,a,(int(a[0]+(b[0]-a[0])*v),int(a[1]+(b[1]-a[1])*v)),(40,30,225),46,cv2.LINE_AA)
        f=cv2.addWeighted(L,.82,f,.18,0)
    if o.get('cal'):
        f=cv2.GaussianBlur(f,(0,0),14);im=Image.fromarray(f[...,::-1]).convert('RGBA');c=calendar(u);sc=.8+.2*back(u/.35);c=c.resize((int(c.width*sc),int(c.height*sc)),Image.BILINEAR);im.alpha_composite(c,((W-c.width)//2,int(560-c.height/2)));f=np.array(im.convert('RGB'))[...,::-1].copy()
    if o.get('bot'):
        X,Y,bw,bh=o['bot'];b,sh=botl(bw,bh);im=Image.fromarray(f[...,::-1]).convert('RGBA');k2=back(u/.45) if i and not S[i-1][7].get('bot') else 1;dy=int(260*(1-k2))
        im.alpha_composite(sh,(X-sh.width//2,Y+b.height//2-85));ly=Y-b.height//2-dy;im.alpha_composite(b,(X-b.width//2,max(0,ly)),(0,max(0,-ly)));f=np.array(im.convert('RGB'))[...,::-1].copy()
    return f
def calendar(u):
    c=Image.new('RGBA',(900,860),(0,0,0,0));sh=Image.new('RGBA',c.size,(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((30,40,870,840),40,fill=(0,0,0,150));c=sh.filter(ImageFilter.GaussianBlur(14));d=ImageDraw.Draw(c)
    d.rounded_rectangle((30,28,870,828),40,fill=WH);d.rounded_rectangle((30,28,870,190),40,fill=TEAL);d.rectangle((30,130,870,190),fill=TEAL)
    t='30 DE ZILE';f=F(XF,92);d.text((450-d.textlength(t,font=f)/2,50),t,font=f,fill=WH);n=int(max(0,(u-.5)/1.7)*30)
    for k in range(30):
        x=66+(k%6)*129;y=215+(k//6)*118;on=k<n;d.rounded_rectangle((x,y,x+118,y+107),18,fill=(222,244,230) if on else (238,242,244));f=F(BF,34);d.text((x+12,y+6),str(k+1),font=f,fill=(90,110,120))
        if on:d.line([(x+36,y+66),(x+56,y+86),(x+94,y+42)],fill=GREEN,width=13,joint='curve')
    return c
WORDS=json.load(open('u1.json'))
def groups():
    g=[];cur=[]
    for k,(w,t) in enumerate(WORDS):
        cur.append((w.upper(),t));n=sum(len(a)+1 for a,_ in cur);nx=len(WORDS[k+1][0]) if k+1<len(WORDS) else 99
        ends=w[-1] in '.?!:' or (w[-1]==',' and n>9);cut=k+1<len(WORDS) and any(abs(s[0]-WORDS[k+1][1])<.06 for s in S)
        if ends or cut or n+nx>26:g.append(cur);cur=[]
    return [(x[0][1],g[i+1][0][1] if i+1<len(g) else END,x) for i,x in enumerate(g)]
GR=groups()
def banner(im,t,by,col):
    if t<1.75:
        k=1+.06*math.exp(-t/.12);L=Image.new('RGBA',(W,300),(0,0,0,0));d=ImageDraw.Draw(L);d.rounded_rectangle((90,30,990,270),26,fill=col+(255,))
        for j,x in enumerate(('TE USTURĂ','CÂND FACI PIPI?')):d.text((540,92+j*108),x,font=F(XF,98),fill=WH,anchor='mm')
        put(im,L,0,by-150,k);return
    for a,b,ws in GR:
        if a-.02<=t<b-.02:
            if t>ws[-1][1]+1.4:return
            sz=62;full=' '.join(w for w,_ in ws);d0=ImageDraw.Draw(im);tw=d0.textlength(full,font=F(XF,sz))
            if tw>960:sz=int(sz*960/tw);tw=d0.textlength(full,font=F(XF,sz))
            f=F(XF,sz);k=eo((t-a+.02)/.12);w=(tw+56)*(.88+.12*k);h=100;L=Image.new('RGBA',(W,150),(0,0,0,0));d=ImageDraw.Draw(L);d.rounded_rectangle((540-w/2,25,540+w/2,25+h),16,fill=col+(255,));x=540-tw/2
            for wd,wt in ws:
                v=eo((t-wt+.05)/.12)
                if v>0:d.text((x+(1-v)*14,25+h/2),wd,font=f,fill=(255,255,255,int(255*v)),anchor='lm')
                x+=d.textlength(wd+' ',font=f)
            im.alpha_composite(L,(0,int(by-75)));return
HR=[(6.29,13.48,1),(13.48,26.45,2),(26.45,33.48,3),(33.48,43.49,4)]
CN=[(12.61,13.48,'1 BACTERIE'),(21.81,25.5,'2 BACTERII'),(25.5,26.45,'4 BACTERII'),(34.9,39.13,'200+ BACTERII')]
def pill(txt,col,sz,h,pad=34,clock=None,tc=WH):
    f=F(XF,sz);tw=f.getlength(txt);x0=30+pad+(h-10 if clock is not None else 0);w=int(x0-30+tw+pad);c=Image.new('RGBA',(w+60,h+60),(0,0,0,0));ImageDraw.Draw(c).rounded_rectangle((30,36,30+w,36+h),h//2,fill=(0,0,0,120));c=c.filter(ImageFilter.GaussianBlur(8));d=ImageDraw.Draw(c);d.rounded_rectangle((30,30,30+w,30+h),h//2,fill=col);d.text((x0,30+h/2),txt,font=f,fill=tc,anchor='lm')
    if clock is not None:
        r=h/2-14;X=30+h/2+4;Y=30+h/2;d.ellipse((X-r,Y-r,X+r,Y+r),fill=WH,outline=(30,50,60),width=7)
        for a,l,wd in((clock*2*math.pi,.72,7),(clock*2*math.pi/12,.48,10)):d.line((X,Y,X+math.sin(a)*r*l,Y-math.cos(a)*r*l),fill=(30,50,60),width=wd)
    return c
def put(im,l,x,y,k=1,a=1):
    if a<=0:return
    if abs(k-1)>.004:w,h=l.size;l=l.resize((max(1,int(w*k)),max(1,int(h*k))),Image.BILINEAR);x+=(w-l.width)/2;y+=(h-l.height)/2
    if a<1:l=l.copy();l.putalpha(l.getchannel('A').point(lambda v:int(v*a)))
    x,y=int(x),int(y)
    if x<=-l.width or y<=-l.height or x>=W or y>=H:return
    im.alpha_composite(l,(max(0,x),max(0,y)),(max(0,-x),max(0,-y)))
def doctor(im,t):
    if t>DOC_OUT+.45:return
    m=src('medic.mp4').at(t/1.25).astype(np.float32);d=m[...,1]-np.maximum(m[...,2],m[...,0]);a=np.clip(1-(d-14)/42,0,1);m[...,1]=np.minimum(m[...,1],np.maximum(m[...,2],m[...,0])+4)
    h=800;w=600;a=cv2.erode(a,np.ones((2,2)));rg=cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC);rg=cv2.addWeighted(rg,1.5,cv2.GaussianBlur(rg,(0,0),1.8),-.5,0);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((a-.12)/.80,0,1);l=Image.fromarray(np.dstack([np.clip(rg[...,::-1],0,255),a*255]).astype(np.uint8),'RGBA');o=eo((t-DOC_OUT)/.45)**2
    sh=Image.new('RGBA',(w+60,h+60),(0,0,0,0));sh.paste((0,0,0,95),(30,30),l.getchannel('A').resize((w,h)).point(lambda v:int(v*.4)));sh=sh.filter(ImageFilter.GaussianBlur(12))
    x=-40-int(640*o);y=H-h;put(im,sh,x-18,y-22);put(im,l,x,y)
def price(new,old):
    c=Image.new('RGBA',(700,300),(0,0,0,0));ImageDraw.Draw(c).rounded_rectangle((30,38,670,268),40,fill=(0,0,0,130));c=c.filter(ImageFilter.GaussianBlur(12));d=ImageDraw.Draw(c);d.rounded_rectangle((30,30,670,260),40,fill=WH)
    if old>0:
        s='130 lei';f=F(BF,56);d.text((350,72),s,font=f,fill=(130,130,130),anchor='mm');w=f.getlength(s);v=eo((old-.12)/.25);d.line((350-w/2-12,80,350-w/2-12+(w+24)*v,66),fill=RED,width=9)
    d.text((350,(172 if old>0 else 145)),'54,99 lei',font=F(XF,118),fill=TEAL,anchor='mm');return c
def cursor():
    im=Image.new('RGBA',(320,440),(0,0,0,0));ImageDraw.Draw(im).polygon([(x*4,y*4) for x,y in[(6,4),(6,86),(26,68),(40,100),(56,93),(42,62),(70,60)]],fill=WH,outline=(0,0,0),width=14);return im.resize((128,176),Image.LANCZOS)
CUR=cursor();COD=pill('PLATA LA LIVRARE',GREEN,46,92);BTN=pill('novensa-romania.ro',RED,68,142,70)
@lru_cache(None)
def small(txt,s):
    f=F(BF,s);w=int(f.getlength(txt));c=Image.new('RGBA',(w+20,s+24),(0,0,0,0));ImageDraw.Draw(c).text((10,6),txt,font=f,fill=WH,stroke_width=3,stroke_fill=(30,30,30));return c
def full(n):
    t=n/FPS;i=max(k for k in range(len(S)) if S[k][0]<=t+1e-6);f=frame(i,t);u=t-S[i][0]
    if S[i][7].get('tr') and u<.2 and i:
        a=u/.2;a=a*a*(3-2*a);pv=frame(i-1,t,'p');M=cv2.getRotationMatrix2D((W/2,H/2),0,1+.12*a);pv=cv2.warpAffine(pv,M,(W,H));f=cv2.addWeighted(pv,1-a,f,a,0)
    im=Image.fromarray(f[...,::-1]).convert('RGBA');doctor(im,t)
    for a,b,h in HR:
        if a<=t<b:put(im,pill(f'ORA {h}',(20,40,52),76,132,34,clock=h-1+eo((t-a)/.9)),20,60,.7+.3*back((t-a)/.3))
    for a,b,x in CN:
        if a<=t<b:put(im,pill(x,RED,50,92),20,210,.7+.3*back((t-a)/.25))
    if t>=69.93:put(im,price(1,t-72.77),190,1105,.75+.25*back((t-69.93)/.35))
    if t>=74.16:put(im,COD,(W-COD.width)/2,1372,.75+.25*back((t-74.16)/.3))
    if t>=75.68:
        v=t-75.68;pr=max(0,1-abs(v-.95)/.12);put(im,BTN,(W-BTN.width)/2,1500,(.8+.2*back(v/.3))*(1-.06*pr)*(1+.012*math.sin(v*9)));c=eo((v-.3)/.5);put(im,CUR,980-230*c,1800-170*c,1-.15*pr,min(1,max(0,(v-.25)/.15)))
    if t>=57.1:put(im,small('Supliment alimentar. Nu înlocuiește tratamentul medical.',30),(W-small('Supliment alimentar. Nu înlocuiește tratamentul medical.',30).width)/2,1830)
    if t<6.29:put(im,small('personaj animat',28),24,1868)
    banner(im,t,S[i][6],S[i][7].get('c',TEAL))
    return np.array(im.convert('RGB'))[...,::-1]
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:cv2.imwrite(f'st_{float(a):05.2f}.jpg',cv2.resize(full(int(float(a)*FPS)),(360,640),interpolation=cv2.INTER_AREA))
    else:
        a,b=map(int,sys.argv[1:3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',f'p_{a:05d}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(full(n).tobytes())
        p.stdin.close();p.wait()
