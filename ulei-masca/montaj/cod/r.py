import cv2,numpy as np,json,sys,subprocess,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import re,glob
cv2.setNumThreads(1)
V=int(os.environ['V'])
_a=open('../v3/r.py').read()
# refolosesc ajutoarele din montajul 1 (fonturi, flacon, calendar, pret, buton, cursor)
def grab(a,b): i=_a.index(a);return _a[i:_a.index(b,i)]
exec(grab("W,H,FPS=","END=79.0"));import glob
exec(grab("TEAL=","S=["))
exec(grab("class Src:","_s={}"));exec(grab("def eo(x)","def mkbottle"));
exec(grab("BOT=mkbottle()","def frame(").replace("BOT=mkbottle()","BOT=Image.open('ref/u_cut.png').convert('RGBA');BOT=BOT.crop(BOT.getbbox())"))
exec(grab("def calendar","WORDS="));exec(grab("def pill(","def doctor("))
CUR=None
exec(grab("def cursor(","CUR=cursor()"));CUR=cursor();BTN=pill('COMANDĂ ACUM',RED,76,150,70);SITE=pill('novensa-romania.ro',(20,40,52),46,84,40)
exec(grab("@lru_cache(None)\ndef small(","def full("))
from cfg import C as ALL
c=ALL[V];S=c['S'];END=c['end'];P=c['p'];DOC=c.get('doc')
WORDS=json.load(open(f'u{V}.json'))
for k in range(1,len(WORDS)):WORDS[k][1]=max(WORDS[k][1],WORDS[k-1][1]+.05)
LAG={1:2,2:1.5,3:2,4:2,5:3,6:0}
FM=json.load(open('faces.json')).get(str(V))
_s={}
def src(p,tag=''):
    if (p,tag) not in _s:_s[p,tag]=Src('cl/'+p+'.mp4')
    return _s[p,tag]
@lru_cache(None)
def still(p):
    f=cv2.imread('im/'+p+'.jpg')
    if False: # eticheta reala peste flaconul din mana
        b=BOT.resize((205,405),Image.LANCZOS).rotate(3.2,Image.BICUBIC,expand=True);im=Image.fromarray(f[...,::-1]).convert('RGBA');L=Image.new('RGBA',im.size,(0,0,0,0));L.alpha_composite(b,(int(222-b.width/2),int(720-b.height/2)));a=np.array(L);yy0,xx0=np.mgrid[0:f.shape[0],0:f.shape[1]];a[...,3][(xx0<131)&(yy0>690)]=0;im.alpha_composite(Image.fromarray(a));f=np.array(im.convert('RGB'))[...,::-1].copy()
    return f
def ftime(t):
    for a,b,p in FM:
        if a-.25<=t<=b+.9:return (p+min(max(t,a),b)-a)/1.25
    raise Exception(('fara fata',t))
def frame(i,t,tag=''):
    t0,p,z0,z1,cx,cy,by,o=S[i];e=S[i+1][0] if i+1<len(S) else END;u=t-t0;q=min(1.1,u/(e-t0))
    if p=='F': f=src(f'fa{V}',tag).at(max(0,ftime(t)-LAG.get(V,0)/24))
    elif os.path.exists(f'cl/{p}.mp4'):
        s=src(p,tag);D=s.n/s.f-.05;a,b=o.get('m',(0,min(D,(e-t0))));f=s.at(min(D,a+(b-a)*min(1,q)))
    else: f=still(p)
    if o.get('fl'):f=f[:,::-1]
    h,w=f.shape[:2];z=(z0+(z1-z0)*q)*(1+.05*math.exp(-u/.09));ch=min(h,w*H/W)/z;cw=ch*W/H
    dx=dy=0
    if 'sh' in o: dx=o['sh']*math.sin(t*23)/z;dy=o['sh']*abs(math.sin(t*13))/z
    x=np.clip(cx*w-cw/2+dx,0,w-cw);y=np.clip(cy*h-ch/2+dy,0,h-ch);k=W/cw
    f=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    s=.5 if k<2 else .75;f=cv2.addWeighted(f,1+s,cv2.GaussianBlur(f,(0,0),1.6*k/1.4),-s,0)
    if 'gl' in o:
        gx,gy,gr,col=o['gl'];X=(gx*w-x)*k;Y=(gy*h-y)*k;r=gr*w*k*(1.05+.12*math.sin(t*7))
        g=np.exp(-((xx-X)**2+(yy-Y)**2)/(r*r))*(.30+.24*math.sin(t*7));g=cv2.resize(g,(W,H))[...,None];f=np.clip(f+g*np.float32(col)*.75,0,255).astype(np.uint8)
    if o.get('dim'): f=(f*(1-.22*min(1,u/.5))).astype(np.uint8)
    if o.get('bw'):
        f=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=(f*.86).astype(np.uint8);L=f.copy();X,Y,r=o['bw']
        for n,(a,b) in enumerate([((X-r,Y-r),(X+r,Y+r)),((X+r,Y-r),(X-r,Y+r))]):
            v=eo((u-.2-.2*n)/.2)
            if v>0:cv2.line(L,a,(int(a[0]+(b[0]-a[0])*v),int(a[1]+(b[1]-a[1])*v)),(40,30,225),46,cv2.LINE_AA)
        f=cv2.addWeighted(L,.82,f,.18,0)
    if o.get('g'):
        f=cv2.GaussianBlur(f,(0,0),14);f=(f*.8).astype(np.uint8);im=Image.fromarray(f[...,::-1]).convert('RGBA');globals()['g_'+o['g']](im,u,t);f=np.array(im.convert('RGB'))[...,::-1].copy()
    if o.get('bot'):
        X,Y,bw,bh=o['bot'];b,sh=botl(bw,bh);im=Image.fromarray(f[...,::-1]).convert('RGBA');k2=back(u/.45) if i and not S[i-1][7].get('bot') else 1;dy=int(260*(1-k2))
        im.alpha_composite(sh,(X-sh.width//2,Y+b.height//2-85));ly=Y-b.height//2-dy;im.alpha_composite(b,(X-b.width//2,max(0,ly)),(0,max(0,-ly)));f=np.array(im.convert('RGB'))[...,::-1].copy()
    return f
def g_cal(im,u,t):
    c=calendar(u);sc=.8+.2*back(u/.35);c=c.resize((int(c.width*sc),int(c.height*sc)),Image.BILINEAR);im.alpha_composite(c,((W-c.width)//2,int(700-c.height/2)))
def card(w,h):
    c=Image.new('RGBA',(w+60,h+60),(0,0,0,0));ImageDraw.Draw(c).rounded_rectangle((30,40,30+w,40+h),40,fill=(0,0,0,150));c=c.filter(ImageFilter.GaussianBlur(14));ImageDraw.Draw(c).rounded_rectangle((30,30,30+w,30+h),40,fill=WH);return c
def g_estro(im,u,t):
    c=card(900,900);d=ImageDraw.Draw(c);d.text((480,95),'ESTROGEN',font=F(XF,76),fill=TEAL,anchor='mm')
    d.line((110,170,110,820,870,820),fill=(60,70,80),width=8);n=eo((u-.15)/1.9) if u<3 else 1;pts=[]
    for j in range(int(100*min(1,max(0,(u-.15)/1.9)))+1):
        q=j/100;pts.append((120+740*q,270+470/(1+math.exp(-(q-.52)*13))))
    if len(pts)>1:d.line(pts,fill=RED,width=20,joint='curve')
    X,Y=pts[-1];d.ellipse((X-24,Y-24,X+24,Y+24),fill=RED)
    d.text((290,868),'30 DE ANI',font=F(BF,38),fill=(60,70,80),anchor='mm');d.text((700,868),'MENOPAUZĂ',font=F(BF,38),fill=RED,anchor='mm');im.alpha_composite(c,(60,250))
def g_half(im,u,t):
    c=card(960,980);d=ImageDraw.Draw(c);d.text((510,120),'BĂRBAȚI LA 60 DE ANI',font=F(XF,64),fill=(40,50,60),anchor='mm')
    for j in range(10):
        X=150+180*(j%5);Y=250+300*(j//5);red=j%2==0 and u>.7+j*.14;col=RED if red else (165,178,188);s=1+.18*math.exp(-max(0,u-.7-j*.14)/.12) if red else 1
        d.ellipse((X-44*s,Y-44*s,X+44*s,Y+44*s),fill=col);d.rounded_rectangle((X-62*s,Y+54,X+62*s,Y+54+130*s),44,fill=col)
    if u>2.0:d.text((510,930),'1 DIN 2: PROSTATĂ MĂRITĂ',font=F(XF,58),fill=RED,anchor='mm')
    im.alpha_composite(c,(30,240))
def g_rigla(im,u,t):
    c=card(960,900);d=ImageDraw.Draw(c)
    def bar(y,cm,col,lab,v):
        full=880*cm/20;d.text((70,y-62),lab,font=F(XF,58),fill=(40,50,60),anchor='lm');d.rounded_rectangle((70,y,70+max(30,full*v),y+110),16,fill=col)
        for k in range(int(cm*v)+1):d.line((70+44*k,y,70+44*k,y+(44 if k%5==0 else 26)),fill=WH,width=5)
        if v>.95:d.text((70+full/2 if cm>10 else 70+full+30,y+190 if cm>10 else y+55),f'{cm} CM',font=F(XF,110),fill=col,anchor='mm' if cm>10 else 'lm')
    bar(170,20,(40,110,190),'EL',eo((u-.3)/1.1));
    if u>2.25:bar(610,4,RED,'TU',eo((u-2.3)/.25))
    im.alpha_composite(c,(30,240))
def groups():
    g=[];cur=[]
    for k,(w,t) in enumerate(WORDS):
        cur.append((w.upper(),t));n=sum(len(a)+1 for a,_ in cur);nx=len(WORDS[k+1][0]) if k+1<len(WORDS) else 99
        ends=w[-1] in '.?!:”' or (w[-1]==',' and n>9);cut=k+1<len(WORDS) and any(abs(s[0]-WORDS[k+1][1])<.06 for s in S)
        if ends or cut or n+nx>26:g.append(cur);cur=[]
    return [(x[0][1],g[i+1][0][1] if i+1<len(g) else END,x) for i,x in enumerate(g)]
GR=groups()
exec(grab("def banner(","HR=[").replace("if t<1.75:","if t<c['tt']:").replace("('TE USTURĂ','CÂND FACI PIPI?')","c['title']"))
_b=banner
def banner(im,t,by,col):
    if t<c['tt']:
        k=1+.06*math.exp(-t/.12);T=c['title'];sz=min(100,int(100*860/max(F(XF,100).getlength(x) for x in T)));hh=int(len(T)*sz*1.1+50);L=Image.new('RGBA',(W,hh+60),(0,0,0,0));d=ImageDraw.Draw(L);d.rounded_rectangle((70,30,1010,30+hh),26,fill=RED+(255,))
        for j,x in enumerate(T):d.text((540,30+25+sz*1.1*(j+.5)),x,font=F(XF,sz),fill=WH,anchor='mm')
        put(im,L,0,c['ty']-L.height/2,k);return
    _b(im,t,by,col)
@lru_cache(None)
def pl(txt,col,cl):
    p=pill(txt,{'d':(20,40,52),'r':RED,'g':GREEN,'t':TEAL,'k':(190,40,110)}[col],66,120,34,clock=cl)
    return p if p.width<=1040 else p.resize((1040,int(p.height*1040/p.width)),Image.LANCZOS)
def doctor(im,t):
    if t>DOC+.45:return
    m=src(f'fa{V}').at(max(0,t/1.25-LAG.get(V,0)/24)).astype(np.float32);d=m[...,1]-np.maximum(m[...,2],m[...,0]);a=np.clip(1-(d-14)/42,0,1);m[...,1]=np.minimum(m[...,1],np.maximum(m[...,2],m[...,0])+4)
    h=800;w=600;a=cv2.erode(a,np.ones((2,2)));rg=cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC);rg=cv2.addWeighted(rg,1.5,cv2.GaussianBlur(rg,(0,0),1.8),-.5,0);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((a-.12)/.80,0,1);l=Image.fromarray(np.dstack([np.clip(rg[...,::-1],0,255),a*255]).astype(np.uint8),'RGBA');o=eo((t-DOC)/.45)**2
    sh=Image.new('RGBA',(w+60,h+60),(0,0,0,0));sh.paste((0,0,0,95),(30,30),l.getchannel('A').point(lambda v:int(v*.4)));sh=sh.filter(ImageFilter.GaussianBlur(12));x=-40-int(640*o);y=H-h
    if x>-590:put(im,sh,x-18,y-22);put(im,l,x,y)
DIS={'u':'Citește eticheta înainte de folosire. Dacă nu trece, mergi la medic.','m':'Imagini ilustrative. Rezultatele pot varia.'}[c['kind']]
def full(n):
    t=n/FPS;i=max(k for k in range(len(S)) if S[k][0]<=t+1e-6);f=frame(i,t);u=t-S[i][0]
    if S[i][7].get('tr') and u<.2 and i and not(S[i-1][1]=='F' and t>S[i][0]+.24):
        a=u/.2;a=a*a*(3-2*a);pv=frame(i-1,t,'p');M=cv2.getRotationMatrix2D((W/2,H/2),0,1+.12*a);pv=cv2.warpAffine(pv,M,(W,H));f=cv2.addWeighted(pv,1-a,f,a,0)
    im=Image.fromarray(f[...,::-1]).convert('RGBA')
    if DOC:doctor(im,t)
    for a,b,x,col,cl in c.get('pills',[]):
        if a<=t<b:
            l=pl(x,col,None)
            if S[i][7].get('bot'):put(im,l,(W-l.width)/2,1330,.7+.3*back((t-a)/.28))
            else:put(im,l,20,60,.7+.3*back((t-a)/.28))
    if t>=P:
        v=t-P;pr=max(0,1-abs(v-.95)/.12);put(im,BTN,(W-BTN.width)/2,1505,(.8+.2*back(v/.3))*(1-.06*pr)*(1+.012*math.sin(v*9)));put(im,SITE,(W-SITE.width)/2,1680,.8+.2*back((v-.15)/.3),min(1,max(0,(v-.15)/.1)));k=eo((v-.3)/.5);put(im,CUR,1000-230*k,1800-190*k,1-.15*pr,min(1,max(0,(v-.25)/.15)))
    if t>=c['dis']:put(im,small(DIS,30),(W-small(DIS,30).width)/2,1830)
    if DOC and t<6:put(im,small('personaj animat',28),24,1868)
    banner(im,t,S[i][6],S[i][7].get('c',TEAL));return np.array(im.convert('RGB'))[...,::-1]
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:cv2.imwrite(f'st{V}_{float(a):05.2f}.jpg',cv2.resize(full(int(float(a)*FPS)),(288,512),interpolation=cv2.INTER_AREA))
    else:
        a,b=map(int,sys.argv[1:3]);o=f'p{V}_{a:05d}.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-f','mp4',o+'.t'],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(full(n).tobytes())
        p.stdin.close();p.wait();os.rename(o+'.t',o)
