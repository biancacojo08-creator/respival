# mijloace de pauze langa marginile cerute
import subprocess,re,json
SEG={1:[(0,50.48)],5:[(0,43.36)],
2:[(5.90,10.85),(23.96,27.52),(29.97,32.38),(35.10,38.41),(46.64,51.69),(58.0,60.55),(66.26,99)],
3:[(4.06,5.84),(20.32,26.47),(33.61,34.74),(38.57,40.56),(52.50,54.62),(57.45,59.19),(68.88,99)],
4:[(3.86,4.95),(13.57,16.87),(26.63,31.03),(40.58,42.6),(44.40,46.13),(61.78,65.31),(66.58,99)],
6:[(4.81,10.68),(21.35,23.12),(29.61,32.61),(36.82,39.89),(43.05,45.27),(48.65,50.04),(60.07,63.08),(73.04,99)]}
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
