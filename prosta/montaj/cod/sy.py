import cv2,numpy as np,soundfile as sf,sys
cv2.setNumThreads(1);k=sys.argv[1]
c=cv2.VideoCapture(f'cl/fa{k}.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[:int(f.shape[0]*.62)]
    F.append(cv2.resize(g,(48,int(48*g.shape[0]/g.shape[1])),interpolation=cv2.INTER_AREA).astype(np.float32))
v,sr=sf.read(f'f{k}.wav');v=v if v.ndim==1 else v.mean(1);w=sr*1.25/24
n=min(len(F),int(len(v)/w));G=np.array(F[:n]);G-=G.mean(0);sd=G.std(0)+3
E=np.array([np.sqrt((v[int(i*w):int((i+1)*w)]**2).mean()+1e-9) for i in range(n)])
r=[]
for l in range(-8,9):
    a=G[max(0,l):n+min(0,l)];e=E[max(0,-l):n-max(0,l)];e=(e-e.mean())/e.std()
    r.append((round(float(np.sort(np.abs((a*e[:,None,None]).mean(0)/sd).ravel())[-12:].mean()),3),l))
print(k,'cadre',len(F),'audio',round(len(v)/w,1),sorted(r,reverse=True)[:4],'| la 0:',dict((b,a) for a,b in r)[0])
