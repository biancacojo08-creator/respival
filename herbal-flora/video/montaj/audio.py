import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter,sosfilt
sr=48000; N=int(81*sr)
v,_=sf.read('../wav/01-andreea.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
subprocess.run('ffmpeg -v error -y -i muz1.mp3 -ar 48000 -ac 2 muz.wav',shell=True,check=True)
m,_=sf.read('muz.wav'); m=m[:N]; m=np.pad(m,((0,N-len(m)),(0,0)))
t=np.arange(N)/sr
db=np.interp(t,[0,3,3.6,37.5,38.0,43.2,46.5,48.5,49.2,73.4,74,80.2,81],[-15,-15,-19,-19,-34,-34,-27,-24,-17,-17,-18,-18,-60])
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
for c in (3.45,12.64,22.96,37.90,48.68,68.22,73.45): add(whoosh(),c-.36,.085)
for c in (15.98,43.41,52.67,65.47): add(whoosh(.5,200,1800),c-.2,.04)
for c in (.12,.45,17.98,24.2,33.95,35.35,43.5,46.95,53.87,59.54,61.18,65.8,75.02,78.12): add(pop(),c,.085)
for i,c in enumerate((56.07,56.67,57.27,57.87)): add(pop(440+80*i),c,.075)
add(thud(),38.87,.22); add(thud(),32.2,.2); add(whoosh(2.6,150,1600),27.3,.09); add(rustle(2.0),30.9,.05)
add(chime(),62.95,.045); add(chime((784,988,1175)),50.05,.035); add(chime(),71.8,.03); add(pop(620),79.38,.08); add(click(),80.2,.16); add(click(),80.28,.08)
mix=np.stack([v,v],1)+m+fx; sf.write('mix.wav',mix.astype(np.float32),sr,subtype='FLOAT')
