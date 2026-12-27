import cv2, numpy as np, json, sys, subprocess, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
W,H,FPS=1080,1920,30
G='../gh/v/'; FT='/home/user/respival/brand/fonts/'
END=81.0
def font(n,s):
    return ImageFont.truetype(FT+n,s)
import glob
FN={k:os.path.basename(next(p for p in sorted(glob.glob(FT+'*')) if v(p.lower()))) for k,v in {
 'x':lambda p:'montserrat' in p and '900' in p,'b':lambda p:'montserrat' in p and '800' in p,'s':lambda p:'caveat' in p}.items()}
# t0, src, src_t, speed, crop(top fraction kept), cx, z0,z1, cy, opts
P=G+'050.mp4'
S=[
(0.00,'talk.mp4',0.00,1,1,.5,1.0,1.03,.42,{}),
(3.45,G+'154.mp4',7.6,1,1,.55,1.12,1.2,.42,{'clean':1,'g':.72,'tr':'flash'}),
(5.85,'talk.mp4',3.42,1,1,.5,1.0,1.03,.42,{}),
(8.26,'talk.mp4',5.83,1,1,.56,1.22,1.3,.40,{}),
(12.64,'g1.mp4',0.0,.55,1,.5,1.0,1.08,.5,{'tr':'flash'}),
(15.98,G+'151.mp4',12.7,1,1,.5,1.0,1.06,.42,{'clean':1,'tr':'diss'}),
(17.79,G+'152.mp4',3.6,1,.72,.52,1.0,1.06,.42,{'g':.85}),
(19.54,'A.jpg',0,1,1,.5,1.32,1.15,.72,{'tr':'diss'}),
(22.96,P,9.6,1,.74,.55,1,1.05,.4,{'g':.8,'tr':'flash'}),
(25.70,'g1.mp4',.9,.84,1,.5,1.0,1.06,.5,{'tr':'diss'}),
(30.81,'g2.mp4',1.7,1.25,1,.62,1.05,1.25,.72,{'purple':1}),
(32.98,G+'158.mp4',19.6,1,.72,.85,1.0,1.08,.42,{'g':.9}),
(34.93,G+'152.mp4',19.8,1,.72,.5,1.0,1.08,.45,{'g':.85}),
(36.18,G+'152.mp4',28.4,1,.72,.55,1.0,1.08,.4,{'g':.85}),
(37.90,'talk.mp4',10.19,1,1,.54,1.06,1.10,.42,{'dark':1,'tr':'flash'}),
(41.05,'talk.mp4',13.34,1,1,.56,1.28,1.34,.40,{'dark':1}),
(43.41,G+'158.mp4',37.7,1,1,.5,1.05,1.12,.45,{'clean':1,'g':.8,'tr':'diss'}),
(46.77,'B.jpg',0,1,1,.5,1.05,1.22,.7,{'tr':'diss'}),
(48.68,G+'158.mp4',27.6,1,1,.42,1.1,1.2,.5,{'clean':1,'g':.75,'tr':'flash'}),
(52.67,P,34.2,1,.74,.5,1.0,1.06,.4,{'tr':'diss'}),
(53.87,P,40.2,1,.74,.7,1,1.08,.4,{'g':.7}),
(56.07,P,32.6,1,.74,.5,1,1.05,.4,{}),
(59.54,G+'152.mp4',49.0,.7,1,.5,1.15,1.28,.38,{'clean':1,'g':.85}),
(61.18,P,35.6,1,.74,.5,1.05,1.12,.4,{}),
(62.85,'g1.mp4',4.9,-1.7,1,.5,1.06,1.0,.5,{'tr':'diss'}),
(65.47,P,46.55,1,.74,.55,1,1.05,.4,{'tr':'diss'}),
(68.22,'talk.mp4',15.67,1,1,.54,1.1,1.14,.42,{'tr':'flash'}),
(71.35,'mix',0,1,1,.5,1.0,1.08,.5,{'tr':'diss'}),
(73.45,'talk.mp4',18.77,1,1,.5,1.0,1.05,.45,{'tr':'flash'}),
]
def shot_end(i): return S[i+1][0] if i+1<len(S) else END
class Src:
    def __init__(s,p):
        s.p=p
        if p.endswith('.mp4'):
            s.c=cv2.VideoCapture(p); s.f=s.c.get(5); s.n=int(s.c.get(7)); s.pos=-1; s.last=None; s.cache={}
    def at(s,t):
        k=max(0,min(s.n-1,int(t*s.f+1e-3)))
        if k==s.pos: return s.last
        if k<s.pos or k-s.pos>60 or s.pos<0:
            s.c.set(cv2.CAP_PROP_POS_FRAMES,k); s.pos=k-1
        while s.pos<k:
            ok,f=s.c.read(); s.pos+=1
            if ok: s.last=f
        return s.last
_src={}
def src(p,tag): 
    if (p,tag) not in _src: _src[p,tag]=Src(p)
    return _src[p,tag]
def clean(f):
    # scoate subtitrarile arse (alb/galben cu contur negru)
    y0,y1=int(H*.68),int(H*.84)
    b=f[y0:y1]; B_,G_,R_=[b[...,i].astype(int) for i in range(3)]
    br=((np.minimum(np.minimum(R_,G_),B_)>205)|((R_>205)&(G_>170)&(B_<140))).astype(np.uint8)
    dk=(b.max(2)<48).astype(np.uint8)
    near=cv2.dilate(dk,np.ones((13,13),np.uint8))
    m=br&near
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    if m.sum()<400: return f
    m=cv2.dilate(m,np.ones((25,25),np.uint8))
    s=.4; bs=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); ms=(cv2.resize(m,(bs.shape[1],bs.shape[0]))>0).astype(np.uint8)*255
    r=cv2.inpaint(bs,ms,5,cv2.INPAINT_TELEA); r=cv2.resize(r,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),4)[...,None]
    f=f.copy(); f[y0:y1]=(b*(1-a)+r*a).astype(np.uint8); return f
def lut(g): return np.clip((np.arange(256)/255.)**g*255,0,255).astype(np.uint8)
VX,VY=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H)); VIG=(1-.45*np.clip(np.hypot(VX,VY)-.35,0,1))[...,None].astype(np.float32)
_im={}
def still(p):
    if p not in _im: _im[p]=cv2.resize(cv2.imread(p),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    return _im[p]
def frame(i,t,tag=0):
    t0,p,st,sp,keep,cx,z0,z1,cy,o=S[i]; e=shot_end(i); u=t-t0; q=u/(e-t0)
    if p=='mix':
        a=still('B.jpg').astype(np.float32); b=still('A.jpg').astype(np.float32); k=np.clip((q-.25)/.45,0,1); k=k*k*(3-2*k); f=(a*(1-k)+b*k).astype(np.uint8)
    elif p.endswith('.jpg'): f=still(p)
    else: f=src(p,tag).at(st+u*sp)
    if o.get('clean'): f=clean(f)
    if o.get('box'): pass
    h,w=f.shape[:2]; ch=h*keep; cw=ch*W/H
    if cw>w: cw=w; ch=cw*H/W
    z=z0+(z1-z0)*q; cw/=z; chz=ch/z
    x=np.clip(cx*w-cw/2,0,w-cw); y=np.clip(cy*ch-chz/2,0,max(0,ch-chz))
    M=np.float32([[W/cw,0,-x*W/cw],[0,H/chz,-y*H/chz]])
    f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if W/cw>1.3: f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),2.2),-.35,0)
    if 'g' in o: f=cv2.LUT(f,lut(o['g']))
    if o.get('purple'):
        hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(np.float32); m=((hsv[...,0]>140)|(hsv[...,0]<8))&(hsv[...,1]>25); hsv[...,1]=np.where(m,np.clip(hsv[...,1]*2.1,0,255),hsv[...,1]); hsv[...,2]=np.clip(hsv[...,2]*np.where(m,1.35,1.05),0,255); f=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    if o.get('dark'):
        k=min(1,u/.5) if i==14 else 1; f=(f*(1-k*(1-VIG*.86))).clip(0,255).astype(np.uint8)
    return f
# ---- text
PINK=(226,46,122)
def T(txt,fn,size,col=(255,255,255),shadow=True):
    return _T(txt,fn,size,col,shadow)
@lru_cache(None)
def _T(txt,fn,size,col,shadow):
    f=font(FN[fn],size); l,t,r,b=f.getbbox(txt); asc,desc=f.getmetrics(); pad=30
    im=Image.new('RGBA',(r+2*pad,asc+desc+2*pad),(0,0,0,0))
    if shadow:
        ImageDraw.Draw(im).text((pad,pad+4),txt,font=f,fill=(0,0,0,235),stroke_width=3,stroke_fill=(0,0,0,235)); im=im.filter(ImageFilter.GaussianBlur(7))
        im=Image.alpha_composite(im,im)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ov).text((pad,pad),txt,font=f,fill=col+(255,))
    return Image.alpha_composite(im,ov)
def tw(txt,fn,size): return font(FN[fn],size).getlength(txt)
@lru_cache(4000)
def blurred(key,b): 
    return key_im[key].filter(ImageFilter.GaussianBlur(b))
key_im={}
def paste(img,layer,x,y,a=1.,blur=0,scale=1.):
    if a<=0: return
    if blur>=1:
        k=id(layer); key_im[k]=layer; layer=blurred(k,int(blur))
    if abs(scale-1)>.004:
        ow,oh=layer.size; layer=layer.resize((max(1,int(ow*scale)),max(1,int(oh*scale))),Image.BILINEAR); x+=(ow-layer.size[0])/2; y+=(oh-layer.size[1])/2
    if a<1:
        layer=layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v:int(v*a)))
    img.alpha_composite(layer,(max(0,int(x)),max(0,int(y)))) if x>=0 and y>=0 else img.alpha_composite(layer.crop((max(0,int(-x)),max(0,int(-y)),*layer.size)),(max(0,int(x)),max(0,int(y))))
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def back(x): x=min(1,max(0,x)); c=1.6; return 1+(c+1)*(x-1)**3+c*(x-1)**2
WORDS=json.load(open('01-andreea.json'))
def groups():
    g=[];cur=[]
    for k,(w,t) in enumerate(WORDS):
        cur.append((w,t)); n=sum(len(a) for a,_ in cur)+len(cur)
        nxt=len(WORDS[k+1][0]) if k+1<len(WORDS) else 99
        if w[-1] in '.,?!:' or len(cur)>=4 or n+nxt>21: g.append(cur);cur=[]
    if cur:g.append(cur)
    return [(x[0][1],(g[i+1][0][1] if i+1<len(g) else END),x) for i,x in enumerate(g)]
GR=groups()
# titluri: t0,t1,y,linii[(text,font,size,color,dt)], ascunde subtitrarea
WH=(255,255,255); GOLD=(255,214,92); RED=(255,92,92); GRN=(150,235,140)
TT=[
(18.0,19.5,170,[('CANDIDA','x',120,WH,0),('= BURUIANA','x',104,(214,160,255),.6)],1),
(24.2,25.66,170,[('NU ALEGE','x',128,RED,0)],1),
(30.95,32.12,200,[('Și cine crește prima?','s',104,WH,0)],1),
(32.2,32.96,190,[('BURUIANA','x',150,(224,150,255),0)],1),
(33.95,34.91,200,[('MÂNCĂRIME','x',120,RED,0)],1),
(35.35,36.16,200,[('USTURIME','x',130,RED,0)],1),
(38.87,41.02,85,[('GREȘEALA','x',138,GOLD,0),('pe care o facem aproape toate','s',74,WH,.5)],1),
(43.5,44.2,190,[('NE OPRIM','x',138,GOLD,0)],1),
(46.95,48.66,190,[('GRĂDINA','x',130,WH,0),('a rămas goală','s',118,WH,.55)],1),
(50.05,52.6,150,[('HERBAL FLORA','x',108,WH,0),('COMPLEX','x',108,(255,170,205),.6)],0),
(53.87,56.0,190,[('1','x',330,PINK,0,'num'),('PLANTE','x',118,WH,.75),('fermentate','s',122,GRN,1.15)],1),
(56.07,59.5,1010,[('USTUROI','x',92,WH,0),('OREGANO','x',92,GRN,.6),('CIMBRU','x',92,WH,1.2),('FRUNZE DE MĂSLIN','x',82,GRN,1.8)],1),
(59.54,61.15,150,[('2','x',330,PINK,0,'num'),('PROPOLIS','x',108,GOLD,.45)],1),
(61.18,62.82,190,[('3','x',330,PINK,0,'num'),('POLEN','x',122,GOLD,.45),('fermentat','s',122,WH,.8)],1),
(63.7,65.44,190,[('ECHILIBRUL','x',118,WH,0),('florei','s',150,(255,190,215),.75)],1),
(65.8,68.2,130,[('O CAPSULĂ','x',104,WH,0),('de două ori pe zi','s',112,WH,.45),('înainte de masă','s',96,GOLD,1.3)],1),
]
def rounded(w,h,r,col,shadow=1):
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0))
    if shadow: ImageDraw.Draw(im).rounded_rectangle((30,38,30+w,38+h),r,fill=(0,0,0,120)); im=im.filter(ImageFilter.GaussianBlur(10))
    ImageDraw.Draw(im).rounded_rectangle((30,30,30+w,30+h),r,fill=col); return im
HOOK=rounded(960,250,34,PINK+(255,)); d=ImageDraw.Draw(HOOK)
for k,l in enumerate(['CANDIDOZA REVINE','DUPĂ ANTIBIOTIC?']):
    s=84; d.text((510-tw(l,'x',s)/2,54+k*98),l,font=font(FN['x'],s),fill=(255,255,255,255))
def mkprice():
    c=rounded(470,215,32,(255,255,255,250)); d=ImageDraw.Draw(c)
    d.text((62,48),'129,99 lei',font=font(FN['b'],48),fill=(140,140,140,255)); w=tw('129,99 lei','b',48); d.line((56,82,68+w,74),fill=(220,40,60,255),width=7)
    d.text((62,108),'64,99 lei',font=font(FN['x'],84),fill=PINK+(255,)); return c
PRICE=mkprice()
def mkpill(t,col,s,h,w): 
    c=rounded(w,h,h//2,col); d=ImageDraw.Draw(c); f=font(FN['x'],s); a,b_=f.getmetrics(); d.text((30+(w-tw(t,'x',s))/2,30+(h-a-b_)/2),t,font=f,fill=(255,255,255,255)); return c
COD=mkpill('PLATA LA LIVRARE',(34,150,72,255),38,76,470)
BTN=mkpill('novensa-romania.ro',PINK+(255,),64,132,820)
def cursor():
    s=4; im=Image.new('RGBA',(100*s//4*4,130*s),(0,0,0,0)); pts=[(6,4),(6,86),(26,68),(40,100),(56,93),(42,62),(70,60)]
    im=Image.new('RGBA',(320,440),(0,0,0,0)); ImageDraw.Draw(im).polygon([(x*4,y*4) for x,y in pts],fill=(255,255,255,255),outline=(0,0,0,255),width=14); return im.resize((112,154),Image.LANCZOS)
CUR=cursor()
FL=S
LX=np.exp(-((VX+.3)**2*1.2+(VY+.5)**2*.6)); LEAK=np.stack([LX*95,LX*175,LX*255],-1).astype(np.float32)+np.float32([60,85,110])
def text(img,t):
    d_=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGBA))
    i=max(k for k in range(len(S)) if S[k][0]<=t+1e-6); talk=S[i][1]=='talk.mp4'
    hide=any(a[0]-.05<=t<a[1] and a[4] for a in TT)
    if t<3.42:
        k=back(t/.35) if t<.35 else 1; out=eo((t-3.2)/.2)
        paste(d_,HOOK,30,38-60*(1-min(1,k)),min(1,.4+t/.2)*(1-out),0,.9+.1*k)
        q=INS.at(5.0*0+min(t*1.05,4.0)); c=q[1176+7:1640-7,315+7:765-7]
        c=cv2.resize(c,(400,400),interpolation=cv2.INTER_CUBIC); im=Image.new('RGBA',(480,480),(0,0,0,0)); sh=Image.new('RGBA',(480,480),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((28,36,452,460),24,fill=(0,0,0,150)); im=sh.filter(ImageFilter.GaussianBlur(12)); ImageDraw.Draw(im).rounded_rectangle((28,28,452,452),24,fill=(255,255,255,255)); im.paste(Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB)),(40,40))
        a=eo((t-.25)/.25); paste(d_,im,580,1180,a*(1-out),0,.8+.2*back((t-.25)/.3))
    for a in TT:
        t0,t1,y,ls,_=a
        if not(t0<=t<t1): continue
        out=eo((t-(t1-.16))/.16); yy=y
        num=[l for l in ls if len(l)>5]
        for l in ls:
            tx,fn,sz,col,dt=l[:5]; u=t-t0-dt; im=T(tx,fn,sz,col); k=eo(u/.28)
            if num and l is num[0]:
                x=70; 
                if u>=0: paste(d_,im,x-30-60*(1-k),y-70,k*(1-out),7*(1-k)); 
                continue
            wd=tw(tx,fn,sz); x=(300 if num else (W-wd)/2); 
            if num: yy0=yy+(38 if len(ls)>2 else 95)
            else: yy0=yy
            if y>900 : x=90
            if u>=0: paste(d_,im,x-30-70*(1-k),yy0-30,k*(1-out),8*(1-k),1)
            yy+=int(sz*1.06)
    if t>=75.0:
        u=t-75.0; k=back(u/.4); paste(d_,PRICE,545,1140,min(1,u/.2),0,.75+.25*k)
    if t>=78.1:
        u=t-78.1; k=back(u/.35); paste(d_,COD,545,1360,min(1,u/.15),0,.8+.2*k)
    if t>=79.35:
        u=t-79.35; k=back(u/.35); pr=max(0,1-abs(u-.85)/.12); paste(d_,BTN,100,1610,min(1,u/.15),0,(.85+.15*k)*(1-.06*pr)*(1+.012*math.sin(u*9)))
        c=eo((u-.25)/.5); paste(d_,CUR,1000-230*c,1850-130*c,min(1,max(0,(u-.2)/.15)),0,1-.15*pr)
    if not hide:
        for g0,g1,ws in GR:
            if g0-.03<=t<g1-.0:
                if t>g0+(ws[-1][1]-g0)+1.3: break
                sz=60; full=' '.join(w for w,_ in ws); tot=tw(full,'b',sz); x=(W-tot)/2; y=1640 if t<3.45 else (1545 if t>=75 else (1560 if talk else 1440))
                for w,wt in ws:
                    k=eo((t-wt+.04)/.16)
                    if k>0: paste(d_,T(w,'b',sz),x-30-10*(1-k),y-30,k,6*(1-k))
                    x+=tw(w+' ','b',sz)
    return cv2.cvtColor(np.array(d_),cv2.COLOR_RGBA2BGR)
INS=None
def full(n):
    t=n/FPS; i=max(k for k in range(len(S)) if S[k][0]<=t+1e-6); f=frame(i,t); u=t-S[i][0]; tr=S[i][9].get('tr')
    if tr=='diss' and u<.36 and i:
        a=u/.36; a=a*a*(3-2*a); p=frame(i-1,min(t,shot_end(i-1)+u),'p'); f=cv2.addWeighted(p,1-a,f,a,0)
    L=0
    if tr=='flash': L=max(L,math.exp(-u/.10))
    if i+1<len(S) and S[i+1][9].get('tr')=='flash':
        v=S[i+1][0]-t; L=max(L,math.exp(-v/.045))
    if L>.02: f=np.clip(f.astype(np.float32)+LEAK*L,0,255).astype(np.uint8)
    return text(f,t)
if __name__=='__main__':
    cv2.setNumThreads(1); INS=Src(G+'154.mp4')
    if sys.argv[1]=='still':
        for a in sys.argv[2:]: cv2.imwrite(f'st_{float(a):05.2f}.jpg',cv2.resize(full(int(float(a)*FPS)),(360,640),interpolation=cv2.INTER_AREA))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2])
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',f'c_{a:05d}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(full(n).tobytes())
        p.stdin.close(); p.wait()
