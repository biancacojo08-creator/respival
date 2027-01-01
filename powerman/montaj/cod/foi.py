import cv2,numpy as np,sys
v,n=sys.argv[1:3];c=cv2.VideoCapture(f'/home/user/respival/powerman/video/{n}.mp4');R=[];k=0
while 1:
    if not c.grab():break
    if k%54==25:
        f=c.retrieve()[1];R.append(cv2.resize(f[285:1635],(192,240),interpolation=cv2.INTER_AREA))
    k+=1
while len(R)%10:R.append(R[0]*0)
cv2.imwrite(f'Q{v}.jpg',np.vstack([np.hstack(R[j:j+10]) for j in range(0,len(R),10)]))
