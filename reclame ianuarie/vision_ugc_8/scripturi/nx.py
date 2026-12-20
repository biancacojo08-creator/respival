import sys, json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from scripts import V
from prompts import P, img_params, REFP, IDS, G
order = list(dict.fromkeys(x for k in V for g in V[k]['segs'] for x in g['shots'] if not x.startswith('h_')))
cmd = sys.argv[1]
if cmd == 'log':
    a = sys.argv[2:]
    with open('ids.tsv', 'a') as f:
        for i in range(0, len(a), 2): f.write(f"{a[i]}\t{a[i+1]}\n")
    sys.exit()
if cmd == 'dl':
    for k, v in IDS.items():
        if k.startswith('img_'): f, u = f'img/{k[4:]}.jpeg', G + v + '.jpeg'
        elif k.startswith('ref_'): f, u = f'img/ref_{k[4:]}.jpeg', G + v + '.jpeg'
        elif k.startswith('vid_'): f, u = f'clip/{k[4:]}.mp4', G + v + '.mp4'
        elif k.startswith('tts_'): f, u = f'vo/{k[4:]}_0.wav', G + v + '.wav'
        else: continue
        if not os.path.exists(f) or os.path.getsize(f) < 5000:
            if subprocess.run(['curl', '-sf', '-o', f, u]).returncode: print('MISSING', k)
    print('imgs', len([x for x in order if os.path.exists(f'img/{x}.jpeg')]), 'clips', len([x for x in order if os.path.exists(f'clip/{x}.mp4')]), '/', len(order)); sys.exit()
n = int(cmd); out = []
for k, p in REFP.items():
    if 'ref_' + k not in IDS and len(out) < n: out.append(('ref_' + k, 'nano-banana', {"prompt": p + " No text.", "aspect_ratio": "9:16"}))
for x in order:
    if len(out) >= n: break
    if 'vid_' + x not in IDS and os.path.exists(f'img/{x}.jpeg') and 'img_' + x in IDS:
        out.append(('vid_' + x, 'seedance-1.0-pro-fast', {"prompt": P[x][1] + ", natural realistic motion, steady camera, no zoom", "image_url": G + IDS['img_' + x] + '.jpeg', "duration": 5, "resolution": "720p", "aspect_ratio": "9:16", "camera_fixed": True}))
for x in order:
    if len(out) >= n: break
    if 'img_' + x in IDS: continue
    pr = img_params(x)
    if any(u is None for u in pr['image_urls']) or (x.split('_')[0] in REFP and 'ref_' + x.split('_')[0] not in IDS): continue
    out.append(('img_' + x, 'nano-banana', pr))
for a, s, p in out: print(a, s, json.dumps(p, ensure_ascii=False))
