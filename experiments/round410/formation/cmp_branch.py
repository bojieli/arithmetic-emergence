#!/usr/bin/env python3
# Compare measured lumps with the (extended) R406 rotating branch. Absolute, no fitted parameter.
import json, glob, os
import numpy as np
from analyze import args, done, m
br = json.load(open('branchx.json'))
bN = np.array([r['N'] for r in br]); bw = np.array([r['wm'] for r in br]); brms = np.array([r['rms'] for r in br])
o = np.argsort(bN); bN, bw, brms = bN[o], bw[o], brms[o]
# R406's own tabulated points (pre-registered)
pre = [(38.40, 0.9494), (44.48, 0.9271), (51.58, 0.8861)]
print('branch: N from %.1f to %.1f, omega/m from %.4f to %.4f' % (bN[0], bN[-1], bw[-1], bw[0]))
print('check against R406 table:')
for N, w in pre:
    print('   N=%6.2f  R406 omega/m=%.4f   extended-branch interp=%.4f  diff %.4f' % (N, w, np.interp(N, bN, bw), np.interp(N, bN, bw) - w))
V40 = 4 * np.pi / 3 * 40 ** 3
def jl(p): return [json.loads(l) for l in open(p)]
rows = []
for pat in ('e6_revpin_*', 's2_revpin_*', 'b4_revpin_*', 'c3_revpin_*', 'r5_dx*_revpin_*', 'y5_*', 'q8_*revpin*'):
    for f in sorted(glob.glob('res/%s.full.jsonl' % pat)):
        n = os.path.basename(f)[:-11]
        try: a = args(n)
        except Exception: continue
        L = jl(f)
        if not L: continue
        T = L[-1]['t']; nbar = (L[0]['N1'] + L[0]['N2']) / (a['N'] * a['dx']) ** 3
        for r in L:
            if r['t'] < 0.75 * T: continue
            for l in r['lumps']:
                J = l[6] - nbar * V40
                if J <= 5 or not (0.2 < l[8] / (m * r['Y0']) < 1.3): continue
                rows.append((a['N'], a['rho0'], a['sigv'], J, l[8] / (m * r['Y0']), l[7], l[9]))
R = np.array([r[3:5] for r in rows])
print('\n%d lump measurements (revised rule, pinned), charge = J40 minus uniform background in r<40' % len(R))
print('%-18s %6s %10s %12s %12s %9s' % ('J_obj bin', 'n', 'J med', 'w/(m Y0)', 'branch w/m', 'ratio'))
for lo, hi in ((10, 30), (30, 50), (50, 80), (80, 150), (150, 300), (300, 600), (600, 1200), (1200, 1e9)):
    s = (R[:, 0] >= lo) & (R[:, 0] < hi)
    if s.sum() < 3: continue
    Jm = np.median(R[s, 0]); wm = R[s, 1].mean(); wb = np.interp(Jm, bN, bw)
    print('[%6g,%7g) %6d %10.1f %12.4f %12.4f %9.3f' % (lo, hi, s.sum(), Jm, wm, wb, wm / wb))
print('\nInverse reading: charge the branch would need to rotate as slowly as measured')
for lo, hi in ((80, 150), (150, 300), (300, 600), (600, 1200), (1200, 1e9)):
    s = (R[:, 0] >= lo) & (R[:, 0] < hi)
    if s.sum() < 3: continue
    wm = R[s, 1].mean()
    Nb = np.interp(-wm, -bw[::-1], bN[::-1]) if bw[-1] <= wm <= bw[0] else np.nan
    print('  measured w/(m Y0) %.4f at J_obj med %8.1f  ->  branch N = %8.1f   (measured/branch = %.2f)' % (
        wm, np.median(R[s, 0]), Nb, np.median(R[s, 0]) / Nb))
