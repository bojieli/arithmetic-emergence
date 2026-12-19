import json, sys, numpy as np
from analyze import *
def growth(name, win=(5., 0.02)):
    a = args(name); L = a['N'] * a['dx']; rho0 = a['rho0']
    ls = lightser(name); t = np.array([r['t'] for r in ls]); pw = np.array([r['pw'] for r in ls])   # (nt,16)
    out = []
    for s in range(1, 9):
        P = pw[:, s - 1]; P0 = np.median(P[1:6])
        k = 2 * np.pi * s / L
        # linear window: P between win[0]*P0 and win[1] (normalised power), after t>=50
        ok = (P > win[0] * P0) & (P < win[1]) & (t >= 20)
        # take contiguous first run
        idx = np.where(ok)[0]
        if len(idx) < 4: out.append((s, k, np.nan, gamma_pred(k, rho0), len(idx))); continue
        # first contiguous block
        br = np.where(np.diff(idx) > 1)[0]
        blk = idx[:br[0] + 1] if len(br) else idx
        if len(blk) < 4: out.append((s, k, np.nan, gamma_pred(k, rho0), len(blk))); continue
        sl = np.polyfit(t[blk], np.log(P[blk]), 1)[0] / 2
        out.append((s, k, sl, gamma_pred(k, rho0), len(blk)))
    return out
if __name__ == '__main__':
    for name in sys.argv[1:]:
        print(name)
        for s, k, g, gp, n in growth(name): print('  shell %d k %.4f  gamma_meas %.5f  gamma_pred %.5f  npts %d' % (s, k, g, gp, n))
