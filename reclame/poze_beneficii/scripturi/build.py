"""Write every config and the command list.  python3 build.py && cat cmds.txt | xargs -P 6 -I{} sh -c {}"""
import json, os
from plan import P
TR = '100% NATURAL  ·  FABRICAT ÎN ROMÂNIA'; CTA = 'COMANDĂ ACUM'
G = 'gen/'; cmds = []
os.makedirs('cfg', exist_ok=True)
def g(p, k):
    special = {('Diabexum_Forte', 'P'): 'd_before.jpg', ('Diabexum_Forte', 'A'): 'd_after.jpg', ('Respival', 'P2'): 'r_bg.jpg'}
    return special.get((p, k), f'{G}{p}_{k}.jpg')
for p, v in P.items():
    out = f'out/{p}'; os.makedirs(out, exist_ok=True)
    prod = f'../xmas/cut2/{p}.png'; mw = v.get('maxw')
    def put(name, c, script, dst):
        if mw: c['maxw'] = {'anim.py': 430, 'ba2.py': 380}.get(script, mw)
        json.dump(c, open(f'cfg/{p}_{name}.json', 'w'), ensure_ascii=False)
        cmds.append(f'python3 {script} cfg/{p}_{name}.json {dst}')
    if 'ba' in v:
        put('ba', dict(before=g(p, 'P'), after=g(p, 'A'), fy_b=.3, fy_a=.4, h1=v['ba'][0], h2=v['ba'][1],
                       lb=v.get('lb', 'ÎNAINTE'), la=v.get('la', 'DUPĂ 30 DE ZILE'), product=prod, ph=520, py=640,
                       l1='100%', l2='NATURAL', r1='FABRICAT', r2='ÎN ROMÂNIA', cta=CTA), 'ba2.py', f'{out}/1_inainte_dupa.jpg')
    base = dict(product=prod, ph=500, py=580 if not mw else 400, by=720, trust=TR, cta=CTA, dur=8.0)
    put('clipP', dict(base, bg=g(p, 'P2'), h1=v['h1'], h2=v['h2'], ben=v['ben']), 'anim.py', f'{out}/2_clip_problema')
    put('clipR', dict(base, bg=g(p, 'R'), h1=v['hr'], h2=v['hr2'], ben=v['benr']), 'anim.py', f'{out}/3_clip_rezultat')
    put('ing', dict(mode='ing', bg=g(p, 'I'), product=prod, ph=480, py=250, by=800, h1=v['name'], h2='INGREDIENTE 100% NATURALE',
                    ben=v['ben'], trust=TR, cta=CTA), 'hero.py', f'{out}/4_ingrediente.jpg')
    put('big', dict(mode='big', bg=g(p, 'S'), product=prod, ph=520, py=560, big=list(v['big']), sub=v['name'],
                    trust=TR, cta=CTA, fy=.6), 'hero.py', f'{out}/5_promisiune.jpg')
open('cmds.txt', 'w').write('\n'.join(cmds) + '\n'); print(len(cmds))
