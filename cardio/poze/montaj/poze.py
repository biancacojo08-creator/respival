import numpy as np,os,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W=1080;K=(28,28,28);R=(190,18,28);O='/home/user/respival/cardio/poze';os.makedirs(O,exist_ok=True)
H=os.path.dirname(os.path.abspath(__file__))+'/'
P=Image.open('../v10/ref/produs.png' if os.path.exists('../v10/ref/produs.png') else H+'produs.png').convert('RGBA')
# (nume, centru flacon x, baza y, inaltime, sus obiect, randuri, sub1, sub2)
A=[('1_inima_nu_are_rezerva',868,926,740,735,[('INIMA',R),('NU ARE',K),('REZERVĂ.',K)],'Ai doar una.','Ai grijă de ea.'),
('2_colesterolul_nu_se_simte',868,890,720,770,[('COLESTEROLUL',K),('NU SE',R),('SIMTE.',K)],'Dar se adună','cu fiecare masă grea.'),
('3_arterele_nu_te_anunta',868,895,730,648,[('ARTERELE',K),('NU TE',R),('ANUNȚĂ.',K)],'Se îngustează încet,','ani la rând.'),
('4_sarea_nu_se_vede',880,850,715,665,[('SAREA',R),('NU SE',K),('VEDE.',K)],'Dar tensiunea','o simte la fiecare masă.'),
('5_tensiunea_mare_tace',868,908,735,690,[('TENSIUNEA',K),('MARE',R),('TACE.',K)],'Tocmai de aceea','e atât de periculoasă.'),
('6_inima_nu_ia_pauza',880,838,705,615,[('INIMA',R),('NU IA',K),('PAUZĂ.',K)],'Bate de 100.000 de ori pe zi.','Tu ce faci pentru ea?')]
rng=np.random.default_rng(5)
def noise(s):
    n=rng.standard_normal((W,W)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),s);return n/n.std()
def ft(s):return ImageFont.truetype('f/Anton.ttf',s)
def op(s,w=700):
    f=ImageFont.truetype('f/Open.ttf',s);ax=f.get_variation_axes();f.set_variation_by_axes([w if b'eight' in a['name'] else 100 for a in ax]);return f
for k,(n,cx,by,bh,ot,T,s1,s2) in enumerate(A,1):
    im=Image.open(f'bg/{k}.jpg').convert('RGB').resize((W,W),Image.LANCZOS)
    # zona textului mai luminoasa
    yy,xx=np.mgrid[0:W,0:W];g=np.exp(-(((xx-320)/420)**2+((yy-330)/380)**2))[...,None]*.34;a=np.asarray(im).astype(float);im=Image.fromarray((a*(1-g)+np.array([240,238,234])*g).astype(np.uint8)).convert('RGBA')
    bw=round(P.width*bh/P.height);b=P.resize((bw,bh),Image.LANCZOS);al=b.getchannel('A');b=Image.fromarray(np.clip(np.asarray(b.convert('RGB')).astype(float)*np.array([1.07,1.115,1.12]),0,255).astype(np.uint8)).convert('RGBA');b.putalpha(al)
    L=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(L);d.ellipse((cx-bw//2-5,by-34,cx+bw//2+45,by+20),fill=(15,10,8,150));im.alpha_composite(L.filter(ImageFilter.GaussianBlur(16)))
    L=Image.new('RGBA',(W,W),(0,0,0,0));ImageDraw.Draw(L).ellipse((cx-bw//2+12,by-22,cx+bw//2-8,by+7),fill=(10,6,5,220));im.alpha_composite(L.filter(ImageFilter.GaussianBlur(5)))
    L=Image.new('RGBA',(W,W),(0,0,0,0));L.paste((20,15,12,70),(cx-bw//2+38,by-bh+30),al);im.alpha_composite(L.filter(ImageFilter.GaussianBlur(26)));im.alpha_composite(b,(cx-bw//2,by-bh))
    # titlu
    x0=54;mw=cx-bw//2-30-x0;f0=ft(200);hs=[]
    for t,c in T:
        bb=f0.getbbox(t);hs.append(min(mw/(bb[2]-bb[0]),1.35 if c==R else 1.0))
    cap=(lambda s:(f0.getbbox('E')[3]-f0.getbbox('E')[1])*s);dia=46;gap=26;avail=ot-150-62
    need=sum(cap(s) for s in hs)+gap*2+(dia*.6);q=min(1,(avail)/need);hs=[s*q for s in hs]
    M=Image.new('L',(W,W),0);CM=Image.new('L',(W,W),0);C=Image.new('RGB',(W,W),K);y=66 
    for (t,c),s in zip(T,hs):
        f=ft(round(200*s));e=f.getbbox('E');extra=22*q if any(z in t for z in 'ĂÂÎ') else 0;y+=extra;bb=f.getbbox(t);ImageDraw.Draw(M).text((x0-bb[0],y-e[1]),t,font=f,fill=255);h=e[3]-e[1]
        if c==R:ImageDraw.Draw(CM).text((x0-bb[0],y-e[1]),t,font=f,fill=255,stroke_width=2,stroke_fill=255)
        y+=h+gap+(14*q if 'Ț' in t else 0)
    C.paste(R,(0,0),CM);m=np.asarray(M).astype(float);w=np.clip((noise(1.1)*.55+noise(7)*.75+2.15)*2.2,.12,1);m=m*w
    im.paste(C,(0,0),Image.fromarray(m.astype(np.uint8)))
    y+=2;d=ImageDraw.Draw(im);
    for i in range(250 if k==3 else 330):d.line((x0+i,y,x0+i,y+3),fill=tuple(int(u) for u in R))
    sz=31
    while max(op(sz).getlength(s1),op(sz).getlength(s2))>mw:sz-=1
    d.text((x0,y+18),s1,font=op(sz),fill=K);d.text((x0,y+18+sz*1.35),s2,font=op(sz),fill=R);print(n,round(y+18+sz*2.6),ot)
    im.convert('RGB').save(f'{O}/cardio_poza_{n}.jpg',quality=94)
