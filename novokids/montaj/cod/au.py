import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt
from cfg import C
V=int(sys.argv[1]);c=C[V];E=c['end'];sr=48000;N=int(E*sr);S=c['S'];P=c['p']
v,_=sf.read(f'wav/u{V}.wav');v=v[:N];v=np.pad(v,(0,N-len(v)))
m,_=sf.read('../v3/muz.wav');o=int((V-2)*0*sr);m=np.concatenate([m,m[sr*8:]])[:N];t=np.arange(N)/sr
h=c['tt'];d=c['dis'];db=np.interp(t,[0,h,h+.6,d-.3,d+.2,E-.8,E],[-16,-16,-20,-20,-17,-18,-60]);m=m*10**(db/20)[:,None]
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

def bell():
    u=np.arange(int(.5*sr))/sr;return sum(np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,k in((1180,7),(2370,10),(3560,14)))/3
def spring():
    u=np.arange(int(.35*sr))/sr;return np.sin(2*np.pi*(260*u+18*np.sin(u*70)/10))*np.exp(-u*8)
add(thud(),0,.2)
for k,s in enumerate(S):
    c0,p,o=s[0],s[1],s[7];tr='tr' in o
    if c0>0:add(whoosh(.45 if tr else .3),c0-.25 if tr else c0-.15,.07 if tr else .035)
    if 'bw' in o:add(buzz(),c0+.22,.07);add(buzz(),c0+.44,.07)
    if o.get('g')=='half':
        for j in range(5):add(pop(560),c0+.7+j*.28,.07)
    if o.get('g')=='cal':
        for j in range(12):add(pop(500+j*22),c0+.5+j*.14,.035)
    if p in('c1','d7','h2'):add(sizzle(2.0),c0,.035)
    if p in('a8','c2','d1'):add(squish(260+k*17%120),c0+.15,.1);add(thud(),c0+.05,.13)
    if p in('a6','b1','h4','f5'):
        for j in range(3):add(drop(),c0+.5+j*.32,.09)
    if p in('a1','a2','c3','a7'):add(spring(),c0+.1,.09);add(spring(),c0+.7,.06)
    if p in('h1','h3','s2','e3','a9'):add(chime(),c0+.1,.03)
    if p in('a3',):
        for j in range(2):add(bell(),c0+.12+j*.3,.075)
    if p in('e1','d4'):
        for j in range(3):add(thud(),c0+.2+j*.45,.13)
for a,b,x,col,cl in c.get('pills',[]):
    if cl:add(tick(),a+.05,.12)
    elif col=='g':add(chime(),a+.02,.035);add(pop(640),a,.07)
    else:add(pop(480),a,.09)
add(chime(),d,.045);add(pop(620),P[0],.1);add(whoosh(.25,900,5000),P[1]+.08,.06);add(pop(560),P[2],.09);add(pop(680),P[3],.09);add(click(),P[3]+.9,.17);add(click(),P[3]+.98,.09)
sf.write(f'mix{V}.wav',(np.stack([v,v],1)+m+fx).astype(np.float32),sr,subtype='FLOAT');print(V,'ok')
