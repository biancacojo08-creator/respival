import cv2,sys,numpy as np
R=[]
for n in sys.argv[2:]:
    i=cv2.imread(f'im/{n}.jpg');i=cv2.resize(i,(int(i.shape[1]*480/i.shape[0]),480));cv2.putText(i,n,(5,28),0,.9,(0,0,255),2);R.append(i)
rows=[];cur=[];w=0
for i in R:
    if w+i.shape[1]>1950:rows.append(cur);cur=[];w=0
    cur.append(i);w+=i.shape[1]
rows.append(cur);W=max(sum(x.shape[1] for x in r) for r in rows)
cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(np.hstack(r),0,0,0,W-sum(x.shape[1] for x in r),0) for r in rows]))
