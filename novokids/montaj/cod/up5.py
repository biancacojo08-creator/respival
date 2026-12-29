import json,sys,subprocess
from concurrent.futures import ThreadPoolExecutor as TP
got={}
def walk(o):
    if isinstance(o,dict):
        for v in o.values():walk(v)
    elif isinstance(o,list):
        for v in o:walk(v)
    elif isinstance(o,str) and '"status":"awaiting_upload"' in o:
        try:d=json.loads(o);got[d['filename']]=d
        except Exception:pass
for l in open('/root/.claude/projects/-home-user-respival/9014f37f-1833-529a-a08f-79a0f1354f4b.jsonl'):
    if 'awaiting_upload' in l and '20261229T19' in l:
        try:walk(json.loads(l))
        except Exception:pass
def up(n):
    d=got[n];c=['curl','-s','-o','/dev/null','-w','%{http_code}','-X','PUT','--data-binary','@'+n]
    for k,v in d['required_headers'].items():
        if k!='Content-Length':c+=['-H',f'{k}: {v}']
    return n,subprocess.run(c+[d['upload_url']],capture_output=True,text=True).stdout,d['url_after_upload']
for r in TP(8).map(up,sys.argv[1:]):print(*r)
