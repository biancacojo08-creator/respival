import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter,sosfilt
sr=48000; N=int(81*sr)
import sys,importlib,math
C=importlib.import_module('c'+sys.argv[1]);v,_=sf.read(f'../wav/{C.KEY}.wav');N=math.floor(len(v)/sr*30)*sr//30;v=v[:N]
LO,LE,SO,CT=C.MU;E=N/sr
m,_=sf.read('muz.wav'); m=m[:N]; m=np.pad(m,((0,N-len(m)),(0,0)))
t=np.arange(N)/sr
db=np.interp(t,[0,3,3.6,LO-.4,LO+.1,LE-.2,LE+.6,SO-.2,SO+.5,CT-.1,CT+.5,E-.8,E],[-15,-15,-19,-19,-34,-34,-21,-20,-17,-17,-18,-18,-60])
m*=10**(db/20)[:,None]
fx=np.zeros((N,2)); rng=np.random.default_rng(3)
def add(s,at,g,pan=0):
    i=int(at*sr); 
    if i<0: s=s[-i:]; i=0
    s=s[:N-i]; fx[i:i+len(s),0]+=s*g*(1-max(0,pan)); fx[i:i+len(s),1]+=s*g*(1+min(0,pan))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def whoosh(d=.6,lo=300,hi=3500):
    n=int(d*sr); x=rng.standard_normal(n); e=np.sin(np.pi*np.linspace(0,1,n)**.8)**2; k=np.linspace(0,1,n)
    y=bp(x,lo,lo*3)*(1-k)+bp(x,hi/3,hi)*k; y*=e; return y/abs(y).max()
def pop(f=520):
    u=np.arange(int(.11*sr))/sr; return np.sin(2*np.pi*(f*u+900*u*u*2))*np.exp(-u*42)
def thud():
    u=np.arange(int(.5*sr))/sr; return np.sin(2*np.pi*(95*u-60*u*u))*np.exp(-u*9)
def click():
    n=int(.03*sr); return rng.standard_normal(n)*np.exp(-np.arange(n)/sr*260)
def chime(fs=(1046,1318,1568,2093),step=.07):
    y=np.zeros(int(1.5*sr))
    for i,f in enumerate(fs):
        a=int(i*step*sr); u=np.arange(len(y)-a)/sr; y[a:]+=np.sin(2*np.pi*f*u)*np.exp(-u*4.5)
    return y/abs(y).max()
def rustle(d):
    n=int(d*sr); x=bp(rng.standard_normal(n),2500,8000); g=np.repeat(rng.random(int(d*22)+2),sr//22)[:n]; g=np.convolve(g,np.ones(400)/400,'same'); y=x*g*np.hanning(n); return y/abs(y).max()
for q in C.S:
    tr=q[-1].get('tr') if isinstance(q[-1],dict) else None
    if tr=='flash': add(whoosh(),q[0]-.36,.085)
    if tr=='diss': add(whoosh(.5,200,1800),q[0]-.2,.04)
P=[.12,.45,C.PR[0],C.PR[1]]
for a in C.TT:
    big=a[3][0]; P+=[a[0]+l[4] for l in a[3] if l[1]=='x']
P=sorted(P);last=-1
for c in P:
    if c-last>.3: add(pop(480+int(c*37)%160),c,.08); last=c
add(thud(),LO+.05,.22)
for c in C.THUD: add(thud(),c,.2)
for c in C.CHIME: add(chime(),c,.045)
b=C.PR[2]; add(pop(620),b+.03,.08); add(click(),b+.85,.16); add(click(),b+.93,.08)
mix=np.stack([v,v],1)+m+fx; sf.write(f'mix{sys.argv[1]}.wav',mix.astype(np.float32),sr,subtype='FLOAT')
