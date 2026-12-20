# job.py img NAME | vid NAME  -> prints {"slug":..., "params":{...}} ; vid needs img_NAME logged in ids.tsv
import sys, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from prompts import P, img_params, IDS, G
kind, x = sys.argv[1], sys.argv[2]
if kind == 'img': print(json.dumps({"slug": "nano-banana", "params": img_params(x)}, ensure_ascii=False))
else: print(json.dumps({"slug": "seedance-1.0-pro-fast", "params": {"prompt": P[x][1] + ", natural realistic motion, steady camera, no zoom", "image_url": G + IDS['img_' + x] + '.jpeg', "duration": 5, "resolution": "720p", "aspect_ratio": "9:16", "camera_fixed": True}}, ensure_ascii=False))
