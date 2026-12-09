# lib.py: split source videos into shots, OCR burned-in text, save shots + index json
import subprocess, json, os, sys, glob
from concurrent.futures import ProcessPoolExecutor
R = os.path.dirname(os.path.abspath(__file__))
def sh(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stdout
def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"'))
def cuts(f):
    o = subprocess.run(f'ffmpeg -i "{f}" -vf "scale=160:-2,select=gt(scene\\,0.28),showinfo" -an -f null -', shell=True, capture_output=True, text=True).stderr
    return [float(x.split(':')[1]) for x in o.split() if x.startswith('pts_time:')]
P = sys.argv[1]
UP = {'dia': ['R11', 'R12', 'R17', 'R18', 'R20'], 'pro': ['R15', 'R10'], 'kid': ['R13', 'R14', 'R23', 'R24']}[P]
SRC = {}
for k in UP: SRC[k] = glob.glob(f'{R}/../r6/src/respival-cadre/{k}_*.mp4')[0]
for f in sorted(glob.glob(f'{R}/src/{P}/*.mp4')): SRC[P + os.path.basename(f)[:-4].split('-')[0].replace('_', '')] = f
os.makedirs(f'{R}/lib', exist_ok=True)
def work(k):
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    f = SRC[k]; D = dur(f); c = [0.0] + [x for x in cuts(f) if x > 0.3] + [D]
    out = []
    for i in range(len(c) - 1):
        a, b = c[i] + 0.04, c[i + 1] - 0.04
        if b - a < 0.7: continue
        nm = f'{k}_{i:02d}'; p = f'{R}/lib/{nm}.mp4'
        sh(f'ffmpeg -v error -y -ss {a:.3f} -i "{f}" -t {b-a:.3f} -an -vf "scale=576:1024:force_original_aspect_ratio=increase,crop=576:1024,fps=30" -c:v libx264 -preset veryfast -crf 17 {p}')
        boxes = []
        for u in (0.15, 0.5, 0.85):
            jp = f'{R}/lib/{nm}_{int(u*100)}.jpg'
            sh(f'ffmpeg -v error -y -ss {(b-a)*u:.3f} -i {p} -frames:v 1 {jp}')
            r, _ = ocr(jp)
            for bx, txt, sc in (r or []):
                if float(sc) < 0.5: continue
                xs = [q[0] for q in bx]; ys = [q[1] for q in bx]
                boxes.append([min(xs), min(ys), max(xs), max(ys), txt])
            if u != 0.5: os.remove(jp)
        out.append(dict(id=nm, src=k, a=round(a, 3), d=round(b - a, 3), text=boxes))
    return out
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(work, list(SRC)))
    allv = [s for r in res for s in r]
    json.dump(allv, open(f'{R}/lib_{P}.json', 'w'), ensure_ascii=False, indent=0)
    print(len(allv), 'shots', sum(s['d'] for s in allv))
