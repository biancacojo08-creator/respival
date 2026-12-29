rm -f st$1_*.jpg; python3 -c "
import sys;sys.argv=['x'];from cfg import C;S=C[$1]['S'];e=C[$1]['end'];T=[s[0] for s in S]+[e]
print(*[round(max(.1,(a+b)/2+.15*(b-a)),2) for a,b in zip(T,T[1:])],sep='\n')" | V=$1 xargs -P4 -n8 python3 r.py still
python3 -c "
import cv2,glob,numpy as np
I=[cv2.resize(cv2.imread(f),(216,384)) for f in sorted(glob.glob('st$1_*.jpg'))]
while len(I)%9:I.append(I[0]*0)
cv2.imwrite('S$1.jpg',np.vstack([np.hstack(I[k:k+9]) for k in range(0,len(I),9)]))"
