import numpy as np,os,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W=1080;K=(28,28,28);R=(190,18,28);O='/home/user/respival/cardio/poze';os.makedirs(O,exist_ok=True)
H=os.path.dirname(os.path.abspath(__file__))+'/'
ALL={
'respival1':(870,890,690,690,[('TUSEA',R),('NU',K),('DOARME.',K)],'Și nu te lasă','nici pe tine.'),
'respival2':(870,912,690,655,[('SIMȚI',K),('UN CACTUS',R),('ÎN GÂT?',K)],'Când tusea seacă','nu te lasă în pace.'),
'hepato1':(848,872,620,705,[('FICATUL',K),('NU',R),('DOARE.',K)],'Dar simte','fiecare masă grea.'),
'hepato2':(848,903,630,700,[('FICATUL',K),('NU A',R),('UITAT.',K)],'Cozonac, friptură, șampanie.','Acum ai grijă de el.'),
'novokids1':(820,898,720,610,[('URSULEȚUL',K),('DOARME.',K),('EL, NU.',R)],'Când ora de culcare','e cea mai grea oră.'),
'novokids2':(830,914,720,675,[('JOACA',K),('NU SE',R),('OPREȘTE?',K)],'E ora de culcare,','dar nu și pentru el.'),
'prosta1':(870,884,700,740,[('PROSTATA',R),('NU TE LASĂ',K),('SĂ DORMI?',K)],'De câte ori te-ai trezit','azi-noapte la baie?'),
'prosta2':(860,925,720,670,[('JETUL',R),('NU MAI E',K),('CE A FOST?',K)],'Stai, aștepți, împingi.','Ai grijă de prostata ta.'),
'diabexum1':(870,905,690,655,[('ZAHĂRUL',K),('NU SE',R),('VEDE.',K)],'Dar glicemia','îl simte la fiecare pahar.'),
'diabexum2':(855,800,670,685,[('POFTA',K),('DE DULCE',R),('NU TACE.',K)],'Una. Apoi încă una.','Te regăsești?'),
'uronova1':(860,893,710,665,[('USTURIMEA',R),('NU',K),('AȘTEAPTĂ.',K)],'Fiecare drum la baie','e un chin?'),
'uronova2':(865,888,710,665,[('VEZICA',K),('NU IA',R),('PAUZĂ?',K)],'Abia ai ieșit de la baie.','Și iar îți vine.'),
'herbal1':(835,938,730,685,[('MÂNCĂRIMEA',K),('NU SE',R),('VEDE.',K)],'Dar tu o simți','toată ziua.'),
'herbal2':(865,922,720,600,[('CANDIDA',K),('SE ÎNTOARCE',R),('MEREU?',K)],'Ai grijă de flora ta','din interior.'),
'vision1':(875,896,710,740,[('ECRANUL',K),('NU IARTĂ',R),('OCHII.',K)],'Ore întregi,','în fiecare zi.'),
'vision2':(865,942,730,725,[('LITERELE',K),('NU S-AU',R),('MICȘORAT.',K)],'Ochii tăi cer','mai multă grijă.'),
'digest1':(772,972,325,570,[('BURTA',K),('STĂ SĂ',K),('PLESNEASCĂ?',R)],'Balonare după fiecare masă?','Colonul tău vrea fibre.',640),
'digest2':(795,926,310,610,[('TRANZITUL',K),('S-A',K),('ÎNNODAT?',R)],'Trei zile fără scaun?','Colonul tău vrea fibre.',640),
'powerman1':(880,938,720,565,[('BATERIA',K),('S-A',K),('DESCĂRCAT?',R)],'Când nu te mai recunoști','în pat.'),
'powerman2':(875,922,720,580,[('SEARA',K),('E PERFECTĂ.',K),('TU?',R)],'Fii sigur pe tine','când contează.'),
'ulei1':(835,942,480,555,[('CIUPERCA',K),('NU PLEACĂ',R),('SINGURĂ.',K)],'Se întinde de la o unghie','la alta.',520),
'ulei2':(868,785,440,640,[('SANDALELE',K),('NU ASCUND',R),('NIMIC.',K)],'Ai grijă de unghiile tale','din timp.',560),
'masca1':(845,932,440,665,[('PĂRUL',K),('NU E',R),('PAIE.',K)],'Chiar dacă așa îl simți','după atâta placă.',540),
'masca2':(865,770,410,650,[('PLACA',K),('NU',R),('IARTĂ.',K)],'Uscat, ars, fără luciu?','Dă-i keratină 15%.',540)}
import sys
O='out';os.makedirs(O,exist_ok=True)
A=[(n,)+v for n,v in ALL.items() if len(sys.argv)<2 or n in sys.argv[1:]]
rng=np.random.default_rng(5)
def noise(s):
    n=rng.standard_normal((W,W)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),s);return n/n.std()
def ft(s):return ImageFont.truetype('f/Anton.ttf',s)
def op(s,w=700):
    f=ImageFont.truetype('f/Open.ttf',s);ax=f.get_variation_axes();f.set_variation_by_axes([w if b'eight' in a['name'] else 100 for a in ax]);return f
for n,cx,by,bh,ot,T,s1,s2,*X in A:
    rng=np.random.default_rng(5);P=Image.open('p/'+n[:-1]+'.png').convert('RGBA');P=P.crop(P.getchannel('A').point(lambda v:255*(v>8)).getbbox())
    im=Image.open(f'b2/{n}.jpg').convert('RGB').resize((W,W),Image.LANCZOS)
    # zona textului mai luminoasa
    yy,xx=np.mgrid[0:W,0:W];g=np.exp(-(((xx-320)/420)**2+((yy-330)/380)**2))[...,None];a=np.asarray(im).astype(float);g=g*np.clip(.34+(190-a[60:650,40:620].mean())/170,.3,.74);im=Image.fromarray((a*(1-g)+np.array([240,238,234])*g).astype(np.uint8)).convert('RGBA')
    bw=round(P.width*bh/P.height);b=P.resize((bw,bh),Image.LANCZOS);al=b.getchannel('A');b=Image.fromarray(np.clip(np.asarray(b.convert('RGB')).astype(float),0,255).astype(np.uint8)).convert('RGBA');b.putalpha(al)
    L=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(L);d.ellipse((cx-bw//2-5,by-34,cx+bw//2+45,by+20),fill=(15,10,8,150));im.alpha_composite(L.filter(ImageFilter.GaussianBlur(16)))
    L=Image.new('RGBA',(W,W),(0,0,0,0));ImageDraw.Draw(L).ellipse((cx-bw//2+12,by-22,cx+bw//2-8,by+7),fill=(10,6,5,220));im.alpha_composite(L.filter(ImageFilter.GaussianBlur(5)))
    L=Image.new('RGBA',(W,W),(0,0,0,0));L.paste((20,15,12,70),(cx-bw//2+38,by-bh+30),al);im.alpha_composite(L.filter(ImageFilter.GaussianBlur(26)));im.alpha_composite(b,(cx-bw//2,by-bh))
    # titlu
    x0=54;mw=X[0] if X else cx-bw//2-30-x0;f0=ft(200);hs=[]
    for t,c in T:
        bb=f0.getbbox(t);hs.append(min(mw/(bb[2]-bb[0]),1.35 if c==R else 1.0))
    cap=(lambda s:(f0.getbbox('E')[3]-f0.getbbox('E')[1])*s);dia=46;gap=26;avail=ot-150-62-20*sum(any(z in t for z in 'ȚȘ') for t,c in T)
    need=sum(cap(s) for s in hs)+gap*2+(dia*.6);q=min(1,(avail)/need);hs=[s*q for s in hs]
    M=Image.new('L',(W,W),0);CM=Image.new('L',(W,W),0);C=Image.new('RGB',(W,W),K);y=66 
    for (t,c),s in zip(T,hs):
        f=ft(round(200*s));e=f.getbbox('E');extra=22*q if any(z in t for z in 'ĂÂÎ') else 0;y+=extra;bb=f.getbbox(t);ix=f.getbbox('I')[0] if t[0]=='Î' else bb[0];ImageDraw.Draw(M).text((x0-ix,y-e[1]),t,font=f,fill=255);h=e[3]-e[1]
        if c==R:ImageDraw.Draw(CM).text((x0-ix,y-e[1]),t,font=f,fill=255,stroke_width=2,stroke_fill=255)
        y+=h+gap+((34*q if any(z in t for z in 'ȚȘ') else 0))
    C.paste(R,(0,0),CM);m=np.asarray(M).astype(float);w=np.clip((noise(1.1)*.55+noise(7)*.75+2.15)*2.2,.12,1);m=m*w
    im.paste(C,(0,0),Image.fromarray(m.astype(np.uint8)))
    y+=2;d=ImageDraw.Draw(im);
    for i in range(250 if 'Ț' in T[2][0] or 'Ș' in T[2][0] else 330):d.line((x0+i,y,x0+i,y+3),fill=tuple(int(u) for u in R))
    sz=31
    while max(op(sz).getlength(s1),op(sz).getlength(s2))>mw:sz-=1
    d.text((x0,y+18),s1,font=op(sz),fill=K);d.text((x0,y+18+sz*1.35),s2,font=op(sz),fill=R);print(n,round(y+18+sz*2.6),ot)
    im.convert('RGB').save(f'{O}/{n}.jpg',quality=94)
