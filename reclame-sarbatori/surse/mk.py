import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1440,1800;K=1.125
F=lambda n,s:ImageFont.truetype(f'/home/user/respival/brand/fonts/Montserrat-{n}.ttf',s)
def bottle():
    im=cv2.imread('dia.png');h,w=im.shape[:2];m=np.zeros((h,w),np.uint8)
    cv2.grabCut(im,m,(140,60,w-280,h-110),np.zeros((1,65)),np.zeros((1,65)),8,0)
    a=np.where((m==1)|(m==3),255,0).astype(np.uint8);c=max(cv2.findContours(a,0,2)[0],key=cv2.contourArea);a[:]=0;cv2.drawContours(a,[c],-1,255,-1)
    e=np.zeros_like(a);cv2.rectangle(e,(0,0),(w,1385),255,-1);cv2.ellipse(e,(502,1385),(336,84),0,0,360,255,-1);a=cv2.bitwise_and(a,e)
    a=cv2.erode(a,np.ones((5,5)));a=cv2.GaussianBlur(a,(5,5),0);return cut(im,a)
def poly(f,pts):
    im=cv2.imread(f);a=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(a,[np.array(pts)],255,cv2.LINE_AA);return cut(im,cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(3,3),0))
def cut(im,a):
    y,x=np.where(a>8);o=Image.fromarray(np.dstack([im[...,::-1],a]));return o.crop((x.min(),y.min(),x.max()+1,y.max()+1))
tea=lambda:poly('tea.jpg',[(88,121),(216,93),(627,112),(626,925),(216,949),(87,906)])
fib=lambda:poly('g/Nova_Digest_Fiber_christmas.jpg',[(202,471),(208,467),(760,433),(799,433),(806,436),(840,462),(897,512),(897,790),(257,842),(204,750)])
G=(24,74,44);N=(16,34,84);Z=(25,25,25);R=(110,14,24);Y=(233,190,60)
FI=dict(old='89,95 lei',new='46,99 lei',tc=G);CO=dict(old='99,99 lei',new='59,99 lei',tc=Z);PA=dict(old='106,98 lei',new='89,99 lei',tc=R);DI=dict(old='99,99 lei',new='59,99 lei',tc=N)
def c_(b,z,dy,h,s,q,p,e=1,off=(0,0),top=0,**k):return dict(b,z=z,dy=dy,h=h,s=s,q=q,p=p,e=e,off=off,top=top,bar=Y,**k)
PW=dict(PA,tc=(255,255,255))
C={
'f1':c_(FI,1,.035,['Susține-ți ficatul','după mesele grele.'],'Mici cu muștar și încă o bere.',[(610,333),(781,392),(743,500),(574,441)],[('tea',.50,.925,.40)],1.38,(-35,20),212),
'f2':c_(FI,1,.085,['Ficatul tău a mâncat','și el sarmale.'],'Acum dă-i și un ceai.',[(498,205),(780,265),(738,454),(458,391)],[('tea',.36,.935,.37)]),
'f3':c_(FI,1.05,.055,['Boeuf la prânz.','Boeuf și seara.'],'Ficatul muncește la fiecare porție.',[(514,265),(796,337),(746,524),(466,452)],[('tea',.40,.915,.37)]),
'c1':c_(CO,1,.10,['Trafic blocat','după sărbători?'],'Cozonac, pâine albă și prea puține fibre.',[(648,411),(695,478),(628,528),(581,461)],[('fib',.42,.94,.255)],2.35,(20,-40),dia=1),
'c2':c_(CO,1,.045,['Ambuteiaj','după sarmale?'],'Fibre și prebiotice pentru tranzitul tău.',[(530,260),(773,256),(769,414),(525,412)],[('fib',.70,.95,.235)]),
'c3':c_(CO,1,.07,['Burtă balonată','după boeuf?'],'Fibre și prebiotice, la plic.',[(492,221),(798,285),(766,458),(460,392)],[('fib',.46,.955,.25)]),
'p1':c_(PW,1.08,.045,['După masa de sărbători,','ai grijă de amândouă.'],'Dimineața ceai pentru ficat. Seara fibre pentru colon.',[(599,338),(743,338),(743,482),(599,482)],[('tea',.27,.93,.34),('fib',.63,.93,.22)],1.6,(-5,-5),circ=1,),
'p2':c_(PA,1,.045,['Sarmale. Boeuf. Cozonac.','Și ficat, și colon.'],'Dimineața ceai pentru ficat. Seara fibre pentru colon.',[(580,308),(808,296),(806,596),(583,600)],[('tea',.25,.935,.31),('fib',.58,.935,.205)]),
'p3':c_(PA,1.04,.0,['Te-a luat valul','la masa de sărbători?'],'Pachetul pentru ficat și colon.',[(580,377),(804,420),(790,611),(545,561)],[('tea',.30,.93,.34),('fib',.67,.93,.215)]),
'd1':c_(DI,1,.06,['Pofta de dulce nu ia','pauză de sărbători.'],'Gogoși cu zahăr și încă una.',[(556,408),(756,452),(728,570),(533,522)],[('dia',.44,.94,.42)]),
'd2':c_(DI,1,.085,['Numeri feliile','de cozonac?'],'Diabexum Forte susține echilibrul glicemic.',[(570,262),(765,250),(768,515),(572,520)],[('dia',.47,.965,.41)]),
'd3':c_(DI,1.05,.02,['Glicemia în','montagne russe?'],'Sarmale, boeuf, cozonac. Și iar de la capăt.',[(516,317),(787,352),(760,549),(488,513)],[('dia',.50,.965,.39)]),
}
def go(n):
    c=C[n];im=cv2.imread(f'sc_{n}.png')
    if c['top']:
        t=int(c['top']*K);r=cv2.GaussianBlur(im[t:t+10].mean(0,keepdims=True).astype(np.float32),(0,0),110)
        n0=np.random.normal(0,1.2,(t+75,im.shape[1],1));f=np.clip((np.arange(t+75)-t)/75,0,1);f=(f*f*(3-2*f))[:,None,None];im[:t+75]=np.clip((r+n0)*(1-f)+im[:t+75]*f,0,255)
    s=W/928*c['z'];M=np.float32([[s,0,W/2-464*s],[0,s,H-1152*s+c['dy']*H]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    top=int(max(0,M[1,2]))
    if top>0:
        r=cv2.GaussianBlur(o[top+4:top+30].mean(0,keepdims=True).astype(np.float32),(501,1),0);o[:top+6]=np.clip(r+np.random.normal(0,1.5,(top+6,W,1)),0,255);b=o[top-60:top+80] if top>60 else None
    o=cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),2),-.25,0)
    P=lambda p:(M@np.array([p[0]*K,p[1]*K,1.]))
    q=np.array([P(p) for p in c['q']]);ce=q.mean(0);Q=ce+(q-ce)*c['e']+np.array(c['off'])
    if c['e']!=1 :
        A=cv2.getAffineTransform(np.float32(q[:3]),np.float32(Q[:3]));wr=cv2.warpAffine(o,A,(W,H),flags=cv2.INTER_CUBIC)
        a=np.zeros((H,W),np.uint8)
        if c.get('circ'):cv2.circle(a,tuple(int(v) for v in Q.mean(0)),int(np.linalg.norm(Q[1]-Q[0])/2)-3,255,-1,cv2.LINE_AA)
        else:
            cv2.fillPoly(a,[np.int32(Q.mean(0)+(Q-Q.mean(0))*(.93 if c.get('dia') else .985))],255,cv2.LINE_AA)
            if c.get('dia'):
                a=cv2.dilate(a,cv2.getStructuringElement(2,(17,17)))
        sh=cv2.GaussianBlur(np.roll(a,(18,12),(0,1)),(0,0),16)/255*.5;o=(o*(1-sh[...,None])).astype(np.uint8)
        al=a[...,None]/255;o=(o*(1-al)+wr*al).astype(np.uint8)
    if c.get('dia'):
        a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.int32(Q.mean(0)+(Q-Q.mean(0))*.93)],255);a=cv2.dilate(a,cv2.getStructuringElement(2,(17,17)))
        g=np.zeros((H,W,3),np.float32);g[:]=(30,190,246);g*=np.linspace(1.08,.86,H)[:,None,None]**2
        i1=cv2.erode(a,cv2.getStructuringElement(2,(15,15)));i2=cv2.erode(a,cv2.getStructuringElement(2,(33,33)));bl=i1-i2
        for m,col in((a,g),(bl,np.full((H,W,3),24.))):
            m=cv2.GaussianBlur(m,(3,3),0)[...,None]/255.;o=np.clip(o*(1-m)+col*m,0,255).astype(np.uint8)
    im=Image.fromarray(o[...,::-1]).convert('RGBA')
    # text pe semn
    TW,TH=(900,600) if not (c.get('dia') or c.get('circ')) else (900,900)
    t=Image.new('RGBA',(TW,TH));d=ImageDraw.Draw(t);tc=c['tc']
    if c.get('dia'):
        t=Image.new('RGBA',(1273,1273));d=ImageDraw.Draw(t);x=y=636;fo=F(800,120);fn=F(900,265);yo,yn,yl=440,650,835
    elif c.get('circ'):x=450;fo=F(800,95);fn=F(900,215);yo,yn,yl=255,430,612
    else:x=450;fo=F(800,105);fn=F(900,262);yo,yn,yl=105,295,498
    a,b=c['new'].split();d.text((x,yn),a,font=fn,fill=tc,anchor='mm');d.text((x,yl),b.upper(),font=F(900,105),fill=tc,anchor='mm')
    d.text((x,yo),c['old'],font=fo,fill=tc,anchor='mm');w=d.textlength(c['old'],font=fo)/2+14
    d.line((x-w,yo+18,x+w,yo-18),fill=(222,30,40) if not c.get('circ') else (255,214,70),width=16)
    if c.get('dia'): # axe orizontale, usor rotit
        ce=Q.mean(0);R=np.linalg.norm(Q[0]-Q[2])/2;ang=-6;t=t.rotate(-ang*0-4,resample=3).resize((int(R*1.82),)*2,3);im.alpha_composite(t,(int(ce[0]-t.width/2),int(ce[1]-t.height/2)))
    else:
        if not c.get('circ'):
            HH=int(900*np.linalg.norm(Q[3]-Q[0])/np.linalg.norm(Q[1]-Q[0]));f=min(1,HH/610);f*=.97;t2=t.resize((int(900*f),int(600*f)),3);t=Image.new('RGBA',(900,HH));t.alpha_composite(t2,((900-t2.width)//2,max(0,(HH-t2.height)//2)));TH=HH
        ar=np.array(t);T=cv2.getPerspectiveTransform(np.float32([[0,0],[TW,0],[TW,TH],[0,TH]]),np.float32(Q));z=ar.astype(np.float32);z[...,:3]*=z[...,3:]/255;z=cv2.warpPerspective(z,T,(W,H),flags=cv2.INTER_AREA)
        al=z[...,3:]/255;b=np.array(im).astype(np.float32);b[...,:3]=b[...,:3]*(1-al)+z[...,:3];im=Image.fromarray(np.clip(b,0,255).astype(np.uint8))
    # produse
    for k,cx,by,ph in c['p']:
        p={'tea':tea,'dia':bottle,'fib':fib}[k]();h=int(ph*H);p=p.resize((int(p.width*h/p.height),h),3);x=int(cx*W-p.width/2);y=int(by*H-h)
        s=Image.new('RGBA',(W,H));dd=ImageDraw.Draw(s);dd.ellipse((x-25,y+h-45,x+p.width+35,y+h+28),fill=(0,0,0,210));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(17)))
        g=Image.new('RGBA',(W,H));g.paste((0,0,0,150),(x+18,y+14),p.split()[3]);im.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
        ar=np.array(p).astype(np.float32);ar[...,:3]*=np.array([1.0,.965,.90])*np.linspace(1.0,.90,h)[:,None,None];im.alpha_composite(Image.fromarray(np.clip(ar,0,255).astype(np.uint8)),(x,y))
    # antet
    g=Image.fromarray(np.dstack([np.zeros((H,W,3),np.uint8),np.repeat((np.clip(1-np.arange(H)/520,0,1)*90)[:,None],W,1).astype(np.uint8)]));im.alpha_composite(g)
    L=Image.open('/home/user/respival/brand/logo-novensa.png').convert('RGBA');al=L.split()[3];L=Image.merge('RGBA',[Image.new('L',L.size,255)]*3+[al]);L=L.resize((330,int(330*L.height/L.width)),3);im.alpha_composite(L,((W-330)//2,34))
    d=ImageDraw.Draw(im);sz=108
    while max(d.textlength(x,font=F(900,sz)) for x in c['h'])>W*.87:sz-=1
    y=128+sz*.55
    for l in c['h']:
        d.text((W/2+2,y+4),l,font=F(900,sz),fill=(0,0,0,110),anchor='mm');d.text((W/2,y),l,font=F(900,sz),fill='white',anchor='mm');y+=sz*1.08
    y-=sz*.30;d.rounded_rectangle((W/2-85,y,W/2+85,y+7),3,fill=c['bar']);ss=58
    while d.textlength(c['s'],font=F(600,ss))>W*.88:ss-=1
    d.text((W/2,y+50),c['s'],font=F(600,ss),fill='white',anchor='mm')
    im.convert('RGB').save(f'o_{n}.jpg',quality=95)
for n in sys.argv[1:]:go(n)
