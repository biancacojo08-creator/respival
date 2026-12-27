import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;N=int(79*sr);E=79.0
v,_=sf.read('../wav/u1.wav');v=v[:N];v=np.pad(v,(0,N-len(v)))
m,_=sf.read('muz.wav');m=m[:N];m=np.pad(m,((0,N-len(m)),(0,0)));t=np.arange(N)/sr
db=np.interp(t,[0,3,3.6,33.4,33.6,42.4,43.4,56.8,57.3,E-.8,E],[-16,-16,-20,-20,-18,-18,-21,-20,-17,-18,-60]);m*=10**(db/20)[:,None]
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

def tick():
    y=np.zeros(int(.7*sr))
    for k,f in enumerate((2300,1700,2300)):
        u=np.arange(int(.05*sr))/sr;a=int(k*.22*sr);y[a:a+len(u)]+=np.sin(2*np.pi*f*u)*np.exp(-u*110)
    return y
def squish(f=300):
    u=np.arange(int(.22*sr))/sr;return np.sin(2*np.pi*(f*u+1500*u*u))*np.exp(-u*14)*np.sin(np.pi*u/.22)
def sizzle(d):
    n=int(d*sr);x=bp(rng.standard_normal(n),3000,9000)*np.hanning(n)*(.6+.4*np.sin(np.arange(n)/sr*60));return x/abs(x).max()
def drop():
    u=np.arange(int(.16*sr))/sr;return np.sin(2*np.pi*(700*u+3200*u*u))*np.exp(-u*28)
def buzz():
    u=np.arange(int(.35*sr))/sr;return np.sign(np.sin(2*np.pi*130*u))*np.exp(-u*7)*.6
from ast import literal_eval
src=open('r.py').read();import re
cuts=[(float(a),'tr=1' in l) for l in src.split('S=[')[1].split('\n]')[0].split('\n') for a in re.findall(r"^\(([\d.]+),",l)]
for c,tr in cuts:
    if c>0: add(whoosh(.45 if tr else .3),c-.25 if tr else c-.15,.07 if tr else .035)
for c in(6.29,13.48,26.45,33.48): add(tick(),c+.05,.13)
add(thud(),33.5,.3);add(thud(),0,.2);add(sizzle(3.4),0,.04);add(sizzle(2.4),41,.045)
for c in(21.8,25.0,25.5): add(squish(260+int(c*10)%90),c,.13)
for c in(41.4,41.75,42.1,48.6,49.6): add(drop(),c,.1)
for c in(44.93,45.15): add(buzz(),c,.07)
for k in range(12): add(pop(500+k*22),51.25+k*.14,.035)
for c in(53.3,55.45): add(chime(),c,.03)
add(chime(),57.2,.05);add(pop(620),69.95,.1);add(whoosh(.25,900,5000),72.85,.06);add(pop(560),74.18,.09);add(pop(680),75.7,.09);add(click(),76.58,.17);add(click(),76.66,.09)
mix=np.stack([v,v],1)+m+fx;sf.write('mix.wav',mix.astype(np.float32),sr,subtype='FLOAT');print(len(cuts))
