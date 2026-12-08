# plong.py: 3-min prostate VSLs, ~50% scenes swapped for existing realistic clips (0 new generations)
import sys, math, subprocess
sys.argv = [sys.argv[0], 'prosta_scurt_noapte'] + sys.argv[1:]
src = open('pshort.py').read().split("name = sys.argv[1]; key, parts = JOBS[name]")[0]
exec(src)
name = sys.argv[2]
STARTS = {
 'prosta_noapte': [0.0, 6.7, 17.5, 28.31, 43.02, 61.85, 76.74, 91.71, 104.19, 130.77, 140.89, 162.3, 168.65],
 'prosta_tir':    [0.0, 7.8, 21.72, 33.05, 45.69, 65.78, 80.68, 92.76, 105.67, 130.74, 143.16, 163.88, 170.58],
 'prosta_sotia':  [0.0, 6.54, 17.45, 27.92, 42.59, 61.67, 72.92, 83.84, 98.88, 123.73, 137.2, 160.44, 168.73],
}
A = 'a_remote a_couch_sleep a_mirror a_phone640 a_stairs a_sunday_nap a_ladder_yawn a_counter a_shrug a_car_sigh a_coffees a_son_ball a_football a_courier a_couch_lunch a_fridge_beer a_grill a_cheers a_ladder_fresh a_final'.split()
AT = 'a_car_sigh a_coffees a_stairs a_mirror a_counter a_shrug a_phone640 a_remote a_couch_sleep a_ladder_yawn a_sunday_nap a_courier a_fridge_beer a_grill a_cheers a_couch_lunch a_son_ball a_football a_ladder_fresh a_final'.split()
B = 'b_window_think b_husband_keys b_kitchen_coffee b_window_snow b_yawn_pc b_office_tired b_calendar_wall b_lemon_water b_yogurt b_empty_plate b_office_window b_spreadsheet b_daughter b_courier b_park b_final a_couch_sleep a_mirror a_stairs a_remote'.split()
LJ = {'prosta_lung_noapte': ('prosta_noapte', A), 'prosta_lung_tir': ('prosta_tir', AT), 'prosta_lung_sotia': ('prosta_sotia', B)}
REAL = {1, 2, 3, 6, 7, 8}
key, pool = LJ[name]
src = f'{S}/pros/out/{key}.mp4'; END = dur(src); st = STARTS[key] + [END]
queue = [(c, o) for o in ('0.1', '1.75', '3.4') for c in pool]; qi = 0
parts = []
for si in range(13):
    if si in REAL:
        n = math.ceil((st[si+1] - st[si]) / 1.65); cl = []
        for _ in range(n): c, o = queue[qi]; qi += 1; cl.append(f'{c}@{o}')
        parts.append((si, cl))
    else: parts.append((si, None))
assert qi <= len(queue), qi
SEG[key] = {i: (st[i], st[i+1]) for i in range(13)}
JOBS[name] = (key, parts)
print(name, 'real subshots', qi, 'of', len(queue))
exec("name = sys.argv[2]; key, parts = JOBS[name]" + open('pshort.py').read().split("name = sys.argv[1]; key, parts = JOBS[name]")[1])
