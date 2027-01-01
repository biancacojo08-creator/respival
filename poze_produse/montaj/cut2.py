import cv2,numpy as np
from PIL import Image
def sv(rgb,a,o):
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),.9);y,x=np.where(a>8);Image.fromarray(np.dstack([rgb,a])[y.min():y.max()+1,x.min():x.max()+1]).save(o)
def pl(s,p):
    a=np.zeros(s[:2],np.uint8);cv2.fillPoly(a,[np.array(p,np.int32)],255);return a
rd=lambda f:cv2.imread(f)[...,::-1]
d=rd('cd/NovensaNovaDigestFiberBox.png')
sv(d,pl(d.shape,[(31,354),(36,351),(1055,289),(1110,318),(1150,347),(1230,438),(1230,450),(1221,920),(128,1006),(31,840)]),'p/digest.png')
h=rd('cd/Novensa_Herbal_Flora_Supplement_Bottle.png')
q=[(394,62),(404,48),(450,36),(540,28),(628,26),(716,28),(806,36),(852,48),(862,62),(864,143),(853,151),(853,163),(835,168),(835,194),(860,201),(852,263),(832,268),(832,303),(868,312),(896,330),(914,356),(922,392),(924,440),(924,1108),(916,1138),(900,1162),(880,1178)]
q+= [(628+250*np.cos(t),1174+20*np.sin(t)) for t in np.linspace(0,np.pi,30)]
q+=[(375,1178),(354,1162),(338,1138),(330,1108),(329,440),(332,392),(341,356),(360,330),(388,312),(424,303),(424,268),(402,263),(395,201),(421,194),(421,168),(402,163),(402,151),(391,143)]
sv(h,pl(h.shape,q),'p/herbal.png')
u=np.array(Image.open('../v7/ref/u_cut.png').convert('RGBA'));a=pl(u.shape,[(4,9),(10,4),(449,8),(449,500),(446,724),(54,731),(6,702)])
k=((u[...,:3].max(2)<135)&(u[...,3]>200)).astype(np.uint8);k[:,:458]=0;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
c=max(cv2.findContours(k,0,2)[0],key=cv2.contourArea);cv2.drawContours(a,[c],-1,255,-1);sv(u[...,:3],a,'p/ulei.png')
m=np.array(Image.open('p/masca.png'));H,W=m.shape[:2];A=np.zeros((H,W),np.uint8)
print(m.shape)
