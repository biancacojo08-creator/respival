import ctypes as C, numpy as np, json, librosa, sys, glob
key=sys.argv[1]
txt=open(key+'.txt').read().strip()
y,sr=librosa.load(f'wav/{key}.wav',sr=16000)
L=C.CDLL(glob.glob('/usr/lib/*/libespeak-ng.so.1')[0])
rate=L.espeak_Initialize(1,500,None,0)
class EV(C.Structure):
    _fields_=[('type',C.c_int),('uid',C.c_uint),('text_position',C.c_int),('length',C.c_int),('audio_position',C.c_int),('sample',C.c_int),('user',C.c_void_p),('id',C.c_char*8)]
pcm=[];words=[]
CB=C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.POINTER(EV))
def cb(w,n,e):
    if w and n: pcm.append(np.ctypeslib.as_array(w,(n,)).copy())
    i=0
    while e[i].type!=0:
        if e[i].type==1: words.append((e[i].text_position-1,e[i].length,e[i].audio_position/1000))
        i+=1
    return 0
c=CB(cb);L.espeak_SetSynthCallback(c);L.espeak_SetVoiceByName(b'ro+m3');L.espeak_SetParameter(1,150,0)
b=txt.encode();L.espeak_Synth(b,len(b)+1,0,0,0,1,None,None);L.espeak_Synchronize()
s=np.concatenate(pcm).astype(float)/32768; s=librosa.resample(s,orig_sr=rate,target_sr=16000)
H=160
def F(x):
    m=librosa.feature.mfcc(y=x,sr=16000,n_mfcc=13,hop_length=H,n_fft=512)
    m=(m-m.mean(1,keepdims=True))/m.std(1,keepdims=True); d=librosa.feature.delta(m)
    return np.vstack([m[:1]*1.5,m[1:],d*.7])
D,wp=librosa.sequence.dtw(F(s),F(y),metric='euclidean',global_constraints=True,band_rad=.12)
wp=wp[::-1]; mp={}
for a,bb in wp: mp.setdefault(a,[]).append(bb)
out=[];toks=[];p=0
for w in txt.split(): 
    i=txt.index(w,p);p=i+len(w);toks.append((i,w))
ts={}
for pos,l,t in words:
    k=max(j for j,(i,w) in enumerate(toks) if i<=pos) if pos>=0 else 0
    ts.setdefault(k,t)
res=[]
for k,(i,w) in enumerate(toks):
    t=ts.get(k)
    f=None if t is None else mp[min(int(t*100),max(mp))]
    res.append([w,None if f is None else float(np.mean(f[:1]))*H/16000+ (0)])
# snap words after punctuation to silence ends
import subprocess,re
e=subprocess.run(['ffmpeg','-hide_banner','-i',f'wav/{key}.wav','-af','silencedetect=n=-38dB:d=0.13','-f','null','-'],capture_output=True,text=True).stderr
sil=list(zip(map(float,re.findall(r'silence_start: (\S+)',e)),map(float,re.findall(r'silence_end: (\S+)',e))))
print('sil',len(sil),[ (round(a,2),round(b,2)) for a,b in sil])
miss=[]
for k in range(1,len(res)):
    if res[k-1][0][-1] in '.,?!:' and res[k][1] is not None:
        c_=min(sil,key=lambda z:abs(z[1]-res[k][1])); 
        dd=c_[1]-res[k][1]
        if abs(dd)<.5: res[k][1]=c_[1]
        else: miss.append((res[k][0],round(res[k][1],2),round(dd,2)))
for k in range(len(res)):
    if res[k][1] is None: res[k][1]=res[k-1][1]+.15
print('miss',miss); json.dump(res,open(f'{key}.json','w'),ensure_ascii=False)
print(' '.join(f'{w}@{t:.2f}' for w,t in res))
