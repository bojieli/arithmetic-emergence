#!/usr/bin/env python3
"""Lump spectroscopy for round 410: omega/m referenced to the BACKGROUND s (=Y0), not the local s.
   Validated on the R406 balls, where omega/(m Y0) must reproduce the pre-registered branch value."""
import json, glob, os, sys
import numpy as np
from analyze import args, done, m

R = 'res'
R406 = [(1.0, 38.40, 0.9494), (1.2, 44.48, 0.9271), (1.5, 51.58, 0.8861)]
def jl(p): return [json.loads(l) for l in open(p)]

def collect(pat, root=R, tfrac=0.75):
    out = []
    for f in sorted(glob.glob('%s/%s.full.jsonl' % (root, pat))):
        n = os.path.basename(f)[:-11]
        if root == R and not done(n): continue
        try: a = args(n)
        except Exception: continue
        L = jl(f)
        if not L: continue
        T = L[-1]['t']
        for r in L:
            if r['t'] < tfrac * T: continue
            Y0 = r['Y0']
            for l in r['lumps']:
                if not np.isfinite(l[8]) or l[8] <= 0: continue
                out.append(dict(name=n, t=r['t'], T=T, rho0=a['rho0'], sigv=a['sigv'], rule=a['rule'],
                                freeze=a['freeze'], pin=a['pin'], NY=a['NY'], N=a['N'], L=a['N'] * a['dx'],
                                J15=l[4], J25=l[5], J40=l[6], E25=l[7], om=l[8], s=l[9], Y0=Y0,
                                wbg=l[8] / (m * Y0), wloc=l[8] / (m * l[9])))
    return out

print('--- calibration on the R406 balls (background reference) ---')
for nm in ('ball1.0_pin', 'ball1.2_pin'):
    P = collect(nm, root='v', tfrac=0.)
    if not P: continue
    w = np.array([p['wbg'] for p in P]); J = np.array([p['J40'] for p in P])
    print('%-12s J40 %.2f  omega/(m Y0) = %.4f +- %.4f   (R406 pre-registered %.4f)' % (
        nm, J.mean(), w.mean(), w.std(), 0.9494 if '1.0' in nm else 0.9271))

print()
print('--- lumps formed from disordered initial data (last 25%% of each run) ---')
print('%-26s %6s %8s %8s %8s %9s %9s' % ('selection', 'nlump', 'J40 med', 'J40 p5', 'J40 p95', 'w/(mY0)', 'sd'))
sets = [('revpin N=128 L=256', 'e6_revpin_*'), ('revpin N=128 L=256 (s2)', 's2_revpin_*'),
        ('revpin N=256 L=512', 'b4_revpin_*'), ('revpin cold N=256', 'c3_revpin_*'),
        ('revfree N=128', '*revfree*'), ('fzpin/noattr N=128', 's2_fzpin_*'),
        ('fzpin/noattr e6', 'e6_fzpin_*'), ('origpin N=128', 's2_origpin_*'),
        ('revpin 125-comp', 'y5_*'), ('revpin dx=1', 'r5_dx1_revpin_*')]
res = {}
for lab, pat in sets:
    P = collect(pat)
    res[lab] = P
    if not P:
        print('%-26s %6d' % (lab, 0)); continue
    J = np.array([p['J40'] for p in P]); w = np.array([p['wbg'] for p in P])
    ok = (w > 0.3) & (w < 1.5)
    print('%-26s %6d %8.1f %8.1f %8.1f %9.4f %9.4f  (%.0f%% in [0.3,1.5])' % (
        lab, len(P), np.median(J), np.percentile(J, 5), np.percentile(J, 95),
        np.median(w[ok]) if ok.sum() else np.nan, w[ok].std() if ok.sum() else np.nan, 100 * ok.mean()))

print()
print('--- omega/(m Y0) binned in J40, revised rule, pinned (all box sizes pooled) ---')
P = res['revpin N=128 L=256'] + res['revpin N=256 L=512'] + res['revpin cold N=256'] + res['revpin dx=1']
J = np.array([p['J40'] for p in P]); w = np.array([p['wbg'] for p in P])
ok = (w > 0.3) & (w < 1.5); J, w = J[ok], w[ok]
for lo, hi in ((10, 40), (40, 60), (60, 100), (100, 200), (200, 400), (400, 800), (800, 1600), (1600, 1e9)):
    s = (J >= lo) & (J < hi)
    if s.sum() < 3: continue
    print('  J40 [%6g,%6g) n=%5d  J40 med %7.1f  omega/(m Y0) = %.4f +- %.4f' % (
        lo, hi, s.sum(), np.median(J[s]), w[s].mean(), w[s].std()))

print()
print('--- same for the noattr (fzpin) control: objects held together WITHOUT the massless field ---')
P = res['fzpin/noattr N=128'] + res['fzpin/noattr e6']
if P:
    J = np.array([p['J40'] for p in P]); w = np.array([p['wbg'] for p in P])
    ok = (w > 0.3) & (w < 1.5); J, w = J[ok], w[ok]
    for lo, hi in ((10, 40), (40, 60), (60, 100), (100, 200), (200, 400), (400, 800), (800, 1e9)):
        s = (J >= lo) & (J < hi)
        if s.sum() < 3: continue
        print('  J40 [%6g,%6g) n=%5d  J40 med %7.1f  omega/(m Y0) = %.4f +- %.4f' % (
            lo, hi, s.sum(), np.median(J[s]), w[s].mean(), w[s].std()))

print()
print('--- per-run late-time lump census, revised rule, N=256 (box-size check) ---')
print('%-34s %7s %5s %9s %9s %8s' % ('run', 'T', 'nl', 'J40 max', 'J40 med', 'F40'))
for pat in ('b4_revpin_*', 'b4_fzpin_*', 'b4_origpin_*', 'r5_dx1_*', 'q8_L512_*', 'q8_L768_*'):
    for f in sorted(glob.glob('%s/%s.full.jsonl' % (R, pat))):
        n = os.path.basename(f)[:-11]
        L = jl(f)
        if not L: continue
        B = L[-1]
        Js = [l[6] for l in B['lumps']]
        print('%-34s %7.0f %5d %9.1f %9.1f %8.3f%s' % (n, B['t'], B['nl'], max(Js) if Js else 0,
              np.median(Js) if Js else 0, sum(Js) / B['N2'] if Js else 0, '' if done(n) else '  [running]'))
