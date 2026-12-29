import cv2,numpy as np,glob,sys
out,names=sys.argv[1],sys.argv[2:]
R=[]
for n in names:
    c=cv2.VideoCapture(f'cl/{n}.mp4');N=int(c.get(7));row=[]
    for k in np.linspace(0,N-2,6).astype(int):
        c.set(1,k);ok,f=c.read();row.append(cv2.resize(f,(135,240)) if ok else np.zeros((240,135,3),np.uint8))
    r=np.hstack(row);cv2.putText(r,f'{n} {N}',(5,25),0,.8,(0,0,255),2);R.append(r)
while len(R)%2:R.append(R[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
