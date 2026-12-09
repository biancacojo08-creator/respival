# split3.py <key>: DP over pauses so each segment's speech rate is closest to the take's average
import sys, subprocess, re, math
import scripts
k = sys.argv[1]; segs = scripts.V[k]['segs']; N = len(segs)
f = f'vo/{k}_full.wav'
o = subprocess.run(f'ffmpeg -i {f} -af silencedetect=noise=-40dB:d=0.2 -f null -', shell=True, capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', o)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
D = float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}', shell=True))
pz = [(s, e) for s, e in zip(st, en) if s > 0.3 and e < D - 0.3]
t0 = en[0] if st and st[0] <= 0.05 else 0; t1 = st[-1] if en and en[-1] >= D - 0.05 else D
L = [len(g['t']) for g in segs]; R = (t1 - t0 - sum(e - s for s, e in pz) * 0.5) / sum(L)
P = [(t0, t0, 9)] + [(s, e, e - s) for s, e in pz] + [(t1, t1, 9)]; M = len(P)
INF = 1e18; dp = [[INF] * M for _ in range(N + 1)]; bk = [[0] * M for _ in range(N + 1)]; dp[0][0] = 0
for i in range(1, N + 1):
    for j in range(1, M):
        for q in range(j):
            if dp[i-1][q] >= INF: continue
            sp = P[j][0] - P[q][1]
            if sp <= 0.3: continue
            c = dp[i-1][q] + math.log(sp / (L[i-1] * R)) ** 2 - (0.08 * min(P[j][2], 1.0) if j < M - 1 else 0)
            if c < dp[i][j]: dp[i][j] = c; bk[i][j] = q
j = M - 1; idx = []
for i in range(N, 0, -1): idx.append(j); j = bk[i][j]
idx = idx[::-1]; b = [0.0] + [(P[j][0] + P[j][1]) / 2 for j in idx[:-1]] + [D]; bad = 0
for i in range(N):
    out = f'vo/{k}_{i}.wav'
    subprocess.run(f'ffmpeg -v error -y -ss {b[i]:.3f} -to {b[i+1]:.3f} -i {f} -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" {out}', shell=True, check=True)
    d = float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {out}', shell=True))
    r = d / L[i] * 100; bad += not (4.8 < r < 9.6)
    print(i, round(d, 2), L[i], round(r, 1), '' if 4.8 < r < 9.6 else '<<')
print('BAD', bad)
