#!/usr/bin/env python3
"""Round 410 consolidated analysis. Run on a box with numpy/scipy (res/ next to it).
   usage: python3 ana2.py <section> ...   sections: val jeans lump ent conv free orig y5 all"""
import json, glob, os, sys, re
import numpy as np
from analyze import load, args, done, lightser, summary, m, gamma_pred
from growth import growth

R = 'res'
SEC = sys.argv[1:] or ['all']
def want(s): return 'all' in SEC or s in SEC

def jl(p):
    return [json.loads(l) for l in open(p)]

# R406 rotating branch, fixed in advance (round406/lift)
R406 = [(1.0, 38.40, 0.9494), (1.2, 44.48, 0.9271), (1.5, 51.58, 0.8861)]

# ---------------------------------------------------------------- validation
if want('val'):
    print('=' * 100); print('VALIDATION')
    for nm in ('ball1.0_pin', 'ball1.2_pin'):
        p = 'val/%s.full.jsonl' % nm
        if not os.path.exists(p): continue
        L = jl(p)
        E = np.array([r['E'] for r in L]); N2 = np.array([r['N2'] for r in L])
        pos = np.array([L_['lumps'][0][:3] for L_ in L if L_['lumps']])
        om = np.array([L_['lumps'][0][8] for L_ in L if L_['lumps']])
        sl = np.array([L_['lumps'][0][9] for L_ in L if L_['lumps']])
        J40 = np.array([L_['lumps'][0][6] for L_ in L if L_['lumps']])
        print('%-12s T=%.0f  dE/E=%.2e  dN2/N2=%.2e  drift=%.2f  E/(m N2)=%.5f  om/m=%.4f+-%.4f  om/(m s)=%.4f  J40=%.2f  N2=%.3f' % (
            nm, L[-1]['t'], abs(E - E[0]).max() / E[0], abs(N2 - N2[0]).max() / N2[0],
            np.abs(pos - pos[0]).max(), E[-1] / (m * N2[-1]), om.mean() / m, om.std() / m,
            om.mean() / (m * sl.mean()), J40.mean(), N2[-1]))
    # 25 vs 125 closure
    try:
        import tarfile
        pass
    except Exception:
        pass
    for pair in (('v/c25', 'v/c125'), ('v/c25', 'v/c125n')):
        if not (os.path.exists(pair[0] + '.full.jsonl') and os.path.exists(pair[1] + '.full.jsonl')): continue
        A = jl(pair[0] + '.full.jsonl'); B = jl(pair[1] + '.full.jsonl')
        n = min(len(A), len(B))
        d = [abs(A[i]['C2s'] - B[i]['C2s']) / A[i]['C2s'] for i in range(n)]
        dE = [abs(A[i]['E'] - B[i]['E']) / abs(A[i]['E']) for i in range(n)]
        print('closure %-10s vs %-10s  max rel dC2s %.3e  max rel dE %.3e  yvar(end)=%.3e' % (
            pair[0], pair[1], max(d), max(dE), B[-1]['yvar']))
    # dt / dx convergence of the same seed
    for nm in sorted(glob.glob('v/cv_*.full.jsonl')):
        L = jl(nm); E = np.array([r['E'] for r in L]); N2 = np.array([r['N2'] for r in L])
        print('%-18s T=%6.0f  C2s(end)=%8.3f  F=%6.3f nl=%3d  dE/E=%.2e dN2/N2=%.2e' % (
            os.path.basename(nm)[:-11], L[-1]['t'], L[-1]['C2s'], L[-1]['F'], L[-1]['nl'],
            abs(E - E[0]).max() / E[0], abs(N2 - N2[0]).max() / N2[0]))

# ---------------------------------------------------------------- Jeans growth, absolute prediction
if want('jeans'):
    print('=' * 100); print('JEANS GROWTH (prediction fixed in advance: 4 pi G = 1, massless field, c=0, no fit)')
    rows = []
    for pre, seeds in (('c3', (1, 2)), ('c2', (None,))):
        for rho in ('2.5e-5', '1e-4', '4e-4'):
            for tag in ('revpin', 'origpin', 'fzpin'):
                for s in seeds:
                    n = '%s_%s_r%s' % (pre, tag, rho) + ('_s%d' % s if s else '')
                    if not done(n): continue
                    for sh, k, g, gp, npt in growth(n, (3, 1e-3)):
                        rows.append(dict(pre=pre, rho=float(rho), tag=tag, seed=s or 0, shell=sh, k=k,
                                         gm=g, gp=gp, npt=npt))
    json.dump(rows, open('jeans_rows2.json', 'w'))
    print('%-8s %-8s %-6s %-7s %-10s %-10s %-8s' % ('rho0', 'config', 'shell', 'k', 'gamma_meas', 'gamma_pred', 'ratio'))
    for rho in (2.5e-5, 1e-4, 4e-4):
        for tag in ('revpin', 'origpin', 'fzpin'):
            for sh in range(1, 9):
                r = [x for x in rows if x['rho'] == rho and x['tag'] == tag and x['shell'] == sh and x['gm'] == x['gm']]
                if not r: continue
                gm = np.array([x['gm'] for x in r]); gp = r[0]['gp']
                if gp <= 0: continue
                print('%-8.2g %-8s %-6d %-7.4f %.5f+-%.5f  %.5f    %.3f (n=%d)' % (
                    rho, tag, sh, r[0]['k'], gm.mean(), gm.std(), gp, gm.mean() / gp, len(r)))
    print('--- aggregate over shells with gamma_pred > 0.3 sqrt(rho0) and shell<=5')
    for rho in (2.5e-5, 1e-4, 4e-4):
        for tag in ('revpin', 'origpin', 'fzpin'):
            e = [x['gm'] / x['gp'] - 1 for x in rows if x['rho'] == rho and x['tag'] == tag and x['gm'] == x['gm']
                 and x['gp'] > 0.3 * np.sqrt(rho) and x['shell'] <= 5]
            if e: print('rho0 %-8.2g %-8s n=%2d  mean(meas/pred-1) %+.3f  rms %.3f' % (rho, tag, len(e), np.mean(e), np.sqrt(np.mean(np.square(e)))))

# ---------------------------------------------------------------- lump properties vs R406 branch
if want('lump'):
    print('=' * 100); print('LUMPS vs R406 ROTATING BRANCH (branch values fixed in advance)')
    print('R406 branch (b, J, omega/m):', R406)
    def lumprops(pat, tlate=0.8):
        out = []
        for f in sorted(glob.glob('%s/%s.full.jsonl' % (R, pat))):
            n = os.path.basename(f)[:-11]
            if not done(n): continue
            a = args(n); L = jl(f); T = L[-1]['t']
            for r in L:
                if r['t'] < tlate * T: continue
                for l in r['lumps']:
                    out.append(dict(name=n, t=r['t'], rho0=a['rho0'], sigv=a['sigv'], rule=a['rule'],
                                    freeze=a['freeze'], pin=a['pin'], NY=a['NY'], N=a['N'],
                                    ns=l[3], J15=l[4], J25=l[5], J40=l[6], E25=l[7], om=l[8], s=l[9]))
        return out
    for pat, lab in (('b4_revpin_*', 'revpin N=256 T=8000'), ('e6_revpin_*', 'revpin N=128 T=4000'),
                     ('s2_revpin_*', 'revpin N=128 T=2000'), ('s2_fzpin_*', 'fzpin(noattr) N=128'),
                     ('s2_origpin_*', 'origpin N=128'), ('y5_revpin_*', 'revpin 125-comp')):
        P = lumprops(pat)
        if not P: print('%-24s no lumps' % lab); continue
        J = np.array([p['J40'] for p in P]); om = np.array([p['om'] for p in P])
        s = np.array([p['s'] for p in P]); E = np.array([p['E25'] for p in P]); J25 = np.array([p['J25'] for p in P])
        w = om / (m * s)
        big = J > 20
        print('%-24s n=%5d  J40 med %6.1f  [%.1f, %.1f]  om/(m s) med %.4f  frac<1: %.3f   E25/(m J25) med %.4f' % (
            lab, len(P), np.median(J), np.percentile(J, 5), np.percentile(J, 95), np.median(w),
            float((w < 1).mean()), np.median(E / (m * J25))))
        if big.sum() > 5:
            print('%-24s   J40>20 subset n=%d: J40 med %.1f  om/(m s) med %.4f +- %.4f' % (
                '', big.sum(), np.median(J[big]), np.median(w[big]), w[big].std()))
        # binned om vs J against branch
        bins = [(10, 25), (25, 35), (35, 42), (42, 48), (48, 56), (56, 80), (80, 1e9)]
        for lo, hi in bins:
            sel = (J >= lo) & (J < hi)
            if sel.sum() < 5: continue
            print('        J40 in [%4g,%4g) n=%5d  om/(m s) = %.4f +- %.4f' % (lo, hi, sel.sum(), w[sel].mean(), w[sel].std()))

# ---------------------------------------------------------------- entropy bookkeeping
if want('ent'):
    print('=' * 100); print('ENTROPY: spatial charge entropy down vs wave entropy up')
    print('%-34s %7s %8s %8s %8s %9s %9s %9s' % ('run', 'T', 'dSc32', 'dSB_ml', 'dSB_p2', 'Eml/E0', 'Ep2/E0', 'dStot'))
    for pat in ('s2_*_r1e-4_v0.15_s1', 'e6_*_r1e-4_v0.15_s1', 'b4_revpin_r1e-4_v0.15_s3', 'e6_*_r4e-4_v0.15_s1'):
        for f in sorted(glob.glob('%s/%s.full.jsonl' % (R, pat))):
            n = os.path.basename(f)[:-11]
            if not done(n): continue
            L = jl(f); A, B = L[0], L[-1]
            dSB = np.array(B['SB']) - np.array(A['SB'])
            print('%-34s %7.0f %8.3f %8.3g %8.3g %9.4f %9.4f %9.3g' % (
                n, B['t'], B['Sc32'] - A['Sc32'], dSB[0], dSB[2],
                B['Emode'][0] / A['E'], B['Emode'][2] / A['E'], dSB.sum()))

# ---------------------------------------------------------------- resolution / box convergence
if want('conv'):
    print('=' * 100); print('CONVERGENCE (dx, dt, box)')
    print('%-34s %5s %4s %6s %7s %8s %6s %6s %8s' % ('run', 'N', 'dx', 'dt', 'T', 'C2s', 'F25', 'F40', 'dSc32'))
    for pat in ('r5_*', 'g1_*', 'e6_*_r1e-4_v0.15_*', 'b4_*_r1e-4_v0.15_*', 's2_*_r1e-4_v0.15_*', 'q8_L768_*', 'q8_dx1_*'):
        for f in sorted(glob.glob('%s/%s.full.jsonl' % (R, pat))):
            n = os.path.basename(f)[:-11]
            if not done(n): continue
            a = args(n); su = summary(n)
            print('%-34s %5d %4g %6g %7.0f %8.3f %6.3f %6.3f %8.3f' % (
                n, a['N'], a['dx'], a['dt'], su['t'], su['C2s'], su['F25'], su['F40'], su['Sc'] - su['Sc0']))

# ---------------------------------------------------------------- free background, P0 test
if want('free'):
    print('=' * 100); print('FREE BACKGROUND: P0  Y0(t) = 1 - rho0 t^2/2  (no fit)')
    print('%-34s %8s %8s %9s %9s %9s' % ('run', 'rho0', 't_zero', 'pred_tz', 'Y0(end)', 'maxdev'))
    for f in sorted(glob.glob('%s/*revfree*.full.jsonl' % R)) + sorted(glob.glob('%s/g1_rev_s*.full.jsonl' % R)) + sorted(glob.glob('%s/g1_rev_fz_s*.full.jsonl' % R)):
        n = os.path.basename(f)[:-11]
        if not done(n): continue
        a = args(n); L = jl(f)
        t = np.array([r['t'] for r in L]); Y = np.array([r['Y0'] for r in L])
        rho0 = a['rho0']; tz = np.sqrt(2 / rho0)
        pred = 1 - rho0 * t ** 2 / 2
        sel = pred > 0.2
        tzm = np.interp(0, -Y, t) if Y.min() < 0 else np.nan
        print('%-34s %8.2g %8.1f %9.1f %9.4f %9.4f' % (n, rho0, tzm, tz, Y[-1], np.abs(Y[sel] - pred[sel]).max()))

# ---------------------------------------------------------------- original rule: charge leakage
if want('orig'):
    print('=' * 100); print('ORIGINAL RULE: pair-2 charge not conserved (P3)')
    print('%-34s %7s %10s %10s %10s %8s' % ('run', 'T', 'N2/N2_0', 'N1/N2_0', 'E/E_0', 'F25(end)'))
    for f in sorted(glob.glob('%s/*orig*.full.jsonl' % R)):
        n = os.path.basename(f)[:-11]
        if not done(n): continue
        L = jl(f)
        print('%-34s %7.0f %10.4f %10.2e %10.6f %8.3f' % (
            n, L[-1]['t'], L[-1]['N2'] / L[0]['N2'], L[-1]['N1'] / L[0]['N2'], L[-1]['E'] / L[0]['E'], L[-1]['F']))

# ---------------------------------------------------------------- 125-component
if want('y5'):
    print('=' * 100); print('125-COMPONENT (y-dependent instability, P5)')
    print('%-34s %7s %8s %8s %10s %8s %8s' % ('run', 'T', 'C2s', 'F40', 'yvar(end)', 'Jmax', 'nl'))
    for f in sorted(glob.glob('%s/y5_*.full.jsonl' % R)) + sorted(glob.glob('%s/q8_y5_*.full.jsonl' % R)):
        n = os.path.basename(f)[:-11]
        if not done(n): continue
        L = jl(f); B = L[-1]
        Jm = max((l[6] for l in B['lumps']), default=0)
        print('%-34s %7.0f %8.3f %8.3f %10.3e %8.1f %8d' % (
            n, B['t'], B['C2s'], sum(l[6] for l in B['lumps']) / B['N2'] if B['lumps'] else 0,
            B['yvar'], Jm, B['nl']))
