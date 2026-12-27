G='../gh/v/';I='im/'
WH=(255,255,255);GOLD=(255,214,92);RED=(255,92,92);GRN=(150,235,140);PINK=(226,46,122);LP=(255,170,205);VIO=(224,150,255)
F={'tr':'flash'};D={'tr':'diss'}
def c(o=None,**k): d=dict(o or {});d.update(k);return d
def rep(t,v,s,sp=1,g=.85,z0=1.0,z1=1.08,cx=.5,keep=.72,tr=None,cy=.42):
    o={'g':g}
    if tr:o['tr']=tr
    return (t,G+v+'.mp4',s,sp,keep,cx,z0,z1,cy,o)
def spi(t,s,tr=None,cx=.5): return rep(t,'050',s,1,1,1.0,1.06,cx,.74,tr,.4)
def jars(t,s,tr=None): return rep(t,'050',s,1,.7,1,1.08,.7,.74,tr,.4)
def caps(t,tr='diss',s=46.55): return rep(t,'050',s,1,1,1,1.05,.55,.74,tr,.4)
def prop(t,s=49.0,tr=None): return (t,G+'152.mp4',s,.7,1,.5,1.15,1.28,.38,c(None,clean=1,g=.85,**({'tr':tr} if tr else {})))
def hand(t,s=27.6,tr='flash'): return (t,G+'158.mp4',s,1,1,.42,1.1,1.2,.5,{'clean':1,'g':.75,'tr':tr})
def st(t,p,z0,z1,cx=.5,cy=.5,tr=None): return (t,p,0,1,1,cx,z0,z1,cy,{'tr':tr} if tr else {})
def T(t,z0=1.0,z1=1.04,cx=.5,cy=.42,**o): return (t,'T',cx,z0,z1,cy,o)
def H(t0,t1,y=150): return (t0,t1,y,[('HERBAL FLORA','x',108,WH,0),('COMPLEX','x',108,LP,.5)],0)
def L(t0,t1,items,y=1010,sz=92): return (t0,t1,y,[(w,'x',sz,[WH,GRN][i%2],round(t-t0,2)) for i,(w,t) in enumerate(items)],1)
def B(t0,t1,*ls,y=180,hide=1): return (t0,t1,y,list(ls),hide)
def x(w,sz=120,col=WH,dt=0): return (w,'x',sz,col,dt)
def s(w,sz=112,col=WH,dt=0): return (w,'s',sz,col,dt)
def N(n): return (n,'x',330,PINK,0,'num')
