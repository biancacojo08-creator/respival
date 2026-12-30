import cv2,numpy as np,soundfile as sf
cv2.setNumThreads(1)
for k,(mx,my) in {1:(.52,.33),2:(.51,.525),3:(.5,.35),4:(.56,.325),5:(.42,.47),6:(.53,.49)}.items():
    c=cv2.VideoCapture(f'cl/fa{k}.mp4');fps=c.get(5);F=[]
    while 1:
        ok,f=c.read()
        if not ok:break
        h,w=f.shape[:2];F.append(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[int((my-.05)*h):int((my+.06)*h),int((mx-.13)*w):int((mx+.13)*w)],(40,30)).astype(np.float32))
    G=np.array(F);o=np.r_[0,np.abs(np.diff(G,axis=0)).mean((1,2))]
    v,sr=sf.read(f'f{k}.wav');W=sr*1.25/24;n=min(len(F),int(len(v)/W));e=np.array([np.sqrt((v[int(i*W):int((i+1)*W)]**2).mean()) for i in range(n)]);o=o[:n]
    s=lambda a:np.convolve(a,[.25,.5,.25],'same');o=s(o);e=s(e)
    def best(a,b):
        r=[]
        for l in range(-10,11):
            i=np.arange(max(a,-l,0),min(b,n-max(l,0)));i=i[(i+l>=0)&(i+l<n)]
            r.append((round(float(np.corrcoef(o[i+l],e[i])[0,1]),2),l))
        return sorted(r,reverse=True)[:3]
    m=3 if n>150 else 2
    print(k,'fps',fps,[best(n*j//m,n*(j+1)//m) for j in range(m)])
