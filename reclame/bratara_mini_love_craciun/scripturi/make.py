import math, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B=sys.argv[1]; FD='/home/user/respival/brand/fonts/'
F=lambda n,s: ImageFont.truetype(FD+n+'.ttf',s)
W,H=1080,1350
GOLD=(246,206,120); WHITE=(255,255,255); RED=(200,22,45); CREAM=(255,240,220)
def base(n):
    im=Image.open(f'{B}/img/{n}.jpg').convert('RGB'); s=max(W/im.width,H/im.height)
    im=im.resize((math.ceil(im.width*s),math.ceil(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    for yy in range(520): d.line((0,yy,W,yy),fill=(10,5,5,int(170*(1-yy/520)**1.3)))
    for yy in range(H-330,H): d.line((0,yy,W,yy),fill=(10,5,5,int(190*((yy-(H-330))/330)**1.4)))
    im.alpha_composite(g); return im
def fit(txt,font,maxw,size):
    d=ImageDraw.Draw(Image.new('RGB',(1,1)))
    while d.textlength(txt,font=F(font,size))>maxw and size>24: size-=2
    return F(font,size)
def text(img,xy,txt,font,fill,anchor='mm'):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+3,xy[1]+5),txt,font=font,fill=(0,0,0,170),anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); ImageDraw.Draw(img).text(xy,txt,font=font,fill=fill,anchor=anchor)
def snow(img,n=70,seed=1):
    random.seed(seed); l=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    for _ in range(n):
        x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(1.5,5); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(110,220)))
    img.alpha_composite(l.filter(ImageFilter.GaussianBlur(0.7)))
def logo(img,y=34,h=40):
    l=Image.open('/home/user/respival/brand/logo-novensa.png').convert('RGBA'); s=h/l.height; l=l.resize((int(l.width*s),h),Image.LANCZOS)
    a=l.split()[3]; l=Image.new('RGBA',l.size,(255,255,255,255)); l.putalpha(a); img.alpha_composite(l,((W-l.width)//2,y))
def price(img,cx,cy):
    d=ImageDraw.Draw(img); r=118
    b=Image.new('RGBA',img.size,(0,0,0,0)); bd=ImageDraw.Draw(b); bd.ellipse((cx-r+5,cy-r+8,cx+r+5,cy+r+8),fill=(0,0,0,130)); img.alpha_composite(b.filter(ImageFilter.GaussianBlur(8)))
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED); d.ellipse((cx-r+10,cy-r+10,cx+r-10,cy+r-10),outline=(255,220,150),width=3)
    d.text((cx,cy-58),'201,99 lei',font=F('Montserrat-600',30),fill=(255,215,215),anchor='mm')
    tw=d.textlength('201,99 lei',font=F('Montserrat-600',30)); d.line((cx-tw/2,cy-56,cx+tw/2,cy-56),fill=WHITE,width=3)
    d.text((cx,cy+2),'129,99',font=F('BarlowCondensed-800',84),fill=WHITE,anchor='mm')
    d.text((cx,cy+58),'LEI',font=F('Montserrat-800',30),fill=GOLD,anchor='mm')
def pill(img,cy,txt,size=34,fg=(30,10,10),bg=GOLD):
    d=ImageDraw.Draw(img); f=fit(txt,'Montserrat-800',W-160,size); tw=d.textlength(txt,font=f)
    box=(W/2-tw/2-36,cy-34,W/2+tw/2+36,cy+34); d.rounded_rectangle(box,34,fill=bg); d.text((W/2,cy+1),txt,font=f,fill=fg,anchor='mm')
NOTE='*Reducerea se calculează față de cel mai mic preț din ultimele 30 de zile.'
ADS=[
 ('s1',['CADOUL DE CRĂCIUN','CARE O FACE SĂ ZÂMBEASCĂ'],'Argint 925 · Cristale · Cutie de catifea',(870,560)),
 ('s2',['O INIMĂ PE CARE','O VA PURTA ÎN FIECARE ZI'],'Brățara MINI LOVE din argint 925',(870,1000)),
 ('s3',['DELICATĂ. STRĂLUCITOARE.','A EI.'],'Mărime reglabilă · Se potrivește oricui',(870,1000)),
 ('s4',['NU ȘTII CE SĂ-I IEI','DE CRĂCIUN?'],'Brățara MINI LOVE · argint 925 cu inimă roz',(880,1010)),
 ('s5',['CADOUL PERFECT','PENTRU EA'],'Argint 925 · Inimă roz · Cutie cadou inclusă',(230,1000)),
]
for i,(n,head,sub,pp) in enumerate(ADS,1):
    im=base(n); snow(im,60,i); logo(im)
    text(im,(W/2,150),head[0],fit(head[0],'BarlowCondensed-800',W-90,104),WHITE)
    text(im,(W/2,262),head[1],fit(head[1],'BarlowCondensed-800',W-90,104),GOLD)
    price(im,*pp)
    pill(im,H-170,sub,32,WHITE,(150,12,32))
    text(im,(W/2,H-88),'COMANDĂ ACUM, PENTRU SUB BRAD 🎄'.replace(' 🎄',''),F('BarlowCondensed-800',54),WHITE)
    ImageDraw.Draw(im).text((W/2,H-30),NOTE,font=F('Inter-400',19),fill=(255,255,255,210),anchor='mm')
    im.convert('RGB').save(f'{B}/out/bratara_craciun_{i}.jpg',quality=93)
