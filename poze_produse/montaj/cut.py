import cv2,numpy as np
from PIL import Image
def white(f,o,roi=None,t=244,close=15):
    im=cv2.imread(f)
    if roi:x,y,X,Y=roi;im=im[y:Y,x:X]
    h,w=im.shape[:2];bg0=np.median(im[:12].reshape(-1,3),0);d=np.abs(im.astype(int)-bg0).max(2)
    n,l=cv2.connectedComponents((d<=t).astype(np.uint8),connectivity=4);b=np.isin(l,[v for v in set(np.r_[l[0],l[-1],l[:,0],l[:,-1]]) if v]);fg=(~b).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8));save(im,fg,o)
def save(im,fg,o,er=3):
    c=max(cv2.findContours(fg,0,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);a=np.zeros(im.shape[:2],np.uint8);cv2.drawContours(a,[c],-1,255,-1);a=cv2.erode(a,np.ones((er,er),np.uint8));a=cv2.GaussianBlur(a,(0,0),.9);x,y,w,h=cv2.boundingRect(c);Image.fromarray(np.dstack([im[...,::-1],a])[y:y+h,x:x+w]).save(o)
def gc(f,o,rect,roi=None):
    im=cv2.imread(f)
    if roi:x,y,X,Y=roi;im=im[y:Y,x:X]
    m=np.zeros(im.shape[:2],np.uint8);cv2.grabCut(im,m,rect,np.zeros((1,65)),np.zeros((1,65)),6,0);fg=((m==1)|(m==3)).astype(np.uint8);fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));save(im,fg,o)
gc('cd/NovensaNovaDigestFiberBox.png','p/digest.png',(20,280,1215,735))
white('cd/Novensa_Herbal_Flora_Supplement_Bottle.png','p/herbal.png',t=7)
gc('cd/masca-packshot.jpg','p/masca.png',(505,610,1035,1025))
gc('cd/eadw463.png','p/crema.png',(10,10,340,990),(500,225,1100,1235))
im=Image.open('../v7/ref/u_cut.png');im.save('p/ulei.png')
