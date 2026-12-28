# mijloace de pauze langa marginile cerute
import subprocess,re,json
SEG={2:[(2.75,6.37),(25.74,30.33),(36.86,41.70),(44.51,45.73),(60.86,63.14),(72.33,99)],
3:[(2.78,5.04),(10.15,12.55),(22.89,24.57),(33.05,38.08),(39.21,40.94),(47.86,49.89),(63.52,65.99),(73.06,99)],
4:[(5.46,8.28),(21.39,22.42),(39.88,42.83),(46.95,48.29),(51.2,53.14),(62.95,65.64),(72.14,99)],
6:[(7.04,10.28),(20.91,22.55),(28.51,33.92),(36.19,38.04),(43.18,46.03),(62.45,65.57),(72.66,74.49)],
1:[(0,47.45)],5:[(0,56.87)]}
import soundfile as sf,numpy as np
M={}
for k,s in SEG.items():
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f'wav/u{k}.wav','-af','silencedetect=n=-36dB:d=0.07','-f','null','-'],capture_output=True,text=True).stderr
    sil=list(zip(map(float,re.findall(r'silence_start: (\S+)',e)),map(float,re.findall(r'silence_end: (\S+)',e))))
    v,sr=sf.read(f'wav/u{k}.wav');E=len(v)/sr;o=[];p=0;m=[]
    def nr(t):
        if t<=0:return 0
        if t>=E:return E
        a=min(sil,key=lambda z:min(abs(z[1]-t),abs(z[0]-t)));r=max(a[0]+.02,a[1]-.06)
        if abs(r-t)>.35:print('!!',k,t,r);return t
        return r
    for a,b in s:
        a,b=nr(a),nr(b);x=v[int(a*sr):int(b*sr)].copy();n=int(.012*sr);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);m.append((round(a,2),round(b,2),round(p,3)));o.append(x);p+=len(x)/sr
    sf.write(f'f{k}.wav',np.concatenate(o),sr);M[k]=m
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'f{k}.wav','-af','atempo=1.25','-b:a','128k',f'f{k}.mp3']);print(k,round(E,2),round(p,1),round(p/1.25*.02,3),m)
json.dump(M,open('faces.json','w'))
