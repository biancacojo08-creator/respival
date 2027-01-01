import cv2,numpy as np,soundfile as sf,sys
k=int(sys.argv[1]);X,Y={1:(190,170),2:(200,310),3:(185,180)}[k];c=cv2.VideoCapture(f'cl/fa{k}.mp4');g=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g.append(cv2.cvtColor(f[Y:Y+100,X:X+110],cv2.COLOR_BGR2GRAY).astype(np.float32))
    if len(g)==240:cv2.imwrite(f'mo{k}.jpg',f[40:300,120:360])
g=np.array(g);v,sr=sf.read(f't{k}.wav');W=sr/24;n=min(len(g),int(len(v)/W));g=g[:n]
e=np.array([np.sqrt((v[int(i*W):int((i+1)*W)]**2).mean()) for i in range(n)]);s=lambda a:np.convolve(a,[.25,.5,.25],'same');e=s(e);d=np.r_[np.zeros((1,)+g.shape[1:]),np.abs(np.diff(g,axis=0))];B=[]
# miscare si intunecime (gura deschisa)
for nm,D in (('misc',d),('intun',-g)):
    for y in range(0,80,8):
        for x in range(0,80,10):
            o=s(D[:,y:y+16,x:x+28].mean((1,2)));o=o-np.convolve(o,np.ones(25)/25,'same')
            for l in range(-8,9):B.append((round(float(np.corrcoef(o[max(0,l):n+min(0,l)],e[max(0,-l):n-max(0,l)])[0,1]),3),l,nm,y,x))
print(k,sorted(B,reverse=True)[:7])
