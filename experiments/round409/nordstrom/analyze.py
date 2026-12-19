#!/usr/bin/env python3
"""Compare each flyby run with the three parameter-free predictions."""
import numpy as np, glob, json, math, sys
import score, predict

GM = float(sys.argv[1]) if len(sys.argv) > 1 else 1.7940   # measured, see results.txt
P, U, S = predict.load_profile()
PDT = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05


def one(nm):
    args = open(nm + '.args').read().split()
    N = int(args[0]); dt = float(args[2]); T = float(args[3])
    K = float(args[12]); b = float(args[14]); w0 = abs(float(args[15]))
    srcA = float(args[16]); amp = float(args[7]); seed = float(args[8])
    z = score.load(nm)
    t = z[:, 0]
    B = score.base(0, 0)
    cy, cw = z[:, B], z[:, B + 1]
    e2 = z[:, B + 5 + 3]
    it = z[:, B + 4]
    # incoming speed from the straight leg
    inc = (cw <= -0.7 * w0) & (cw >= -w0 - 1)
    v = float(np.polyfit(t[inc], cw[inc], 1)[0]) if inc.sum() > 5 else float('nan')
    early = t <= 0.08 * t[-1]
    v0 = float(np.polyfit(t[early], cw[early], 1)[0])
    vy0 = float(np.polyfit(t[early], cy[early], 1)[0])
    meas = score.angle(t, cw, cy, b, w0)
    out = dict(name=nm, N=N, dt=dt, K=K, b=b, w0=w0, srcA=srcA, amp=amp, seed=seed,
               v=v, v0=v0, vy0=vy0, retention=float(e2[-1] / e2[0]), maxit=int(it.max()),
               Edrift=float(z[-1, 11] / z[0, 11] - 1),
               alpha=meas['alpha'] if meas else float('nan'),
               slope_in=meas['slope_in'] if meas else float('nan'),
               slope_out=meas['slope_out'] if meas else float('nan'))
    B1 = score.base(0, 1)
    m1 = score.angle(t, z[:, B1 + 1], z[:, B1], b, w0)
    out['alpha_w1'] = m1['alpha'] if m1 else float('nan')
    # source trajectory (measured) for the predictor; absent in no-source controls
    Bs = score.base(1, 0)
    if srcA != 0 and not np.all(z[:, Bs:Bs + 5] == 0):
        ys, ws = z[:, Bs], z[:, Bs + 1]
        out['src_dy'] = float(ys[-1] - ys[0])
        out['src_dw'] = float(ws[-1] - ws[0])
        out['src_py'] = float(z[-1, Bs + 5 + 42])
        out['mov_py'] = float(z[-1, B + 5 + 42])
        out['mov_py0'] = float(z[0, B + 5 + 42])
        out['mov_pw'] = float(z[-1, B + 5 + 43])
    else:
        ys = np.zeros_like(t); ws = np.zeros_like(t)
    if srcA != 0 and np.isfinite(v):
        sfac = seed * srcA ** 2
        F = predict.Field(sfac, P, S)
        GMr = GM * sfac
        out['GM'] = GMr
        for th in ('nordstrom', 'newton', 'gr'):
            tt, py, pw = predict.integrate(th, F, GMr, 1.0,
                                           [0.0, float(cy[0]), float(cw[0])], [0.0, vy0, v0],
                                           t[-1], t, ys, ws, dt=float(PDT))
            out['alpha_' + th] = predict.angle_of(pw, py, b, w0)
        for th in ('nordstrom', 'newton', 'gr'):
            a = out['alpha_' + th]
            out['ratio_' + th] = out['alpha'] / a if a and np.isfinite(a) and a != 0 else float('nan')
        out['Lambda'] = out['alpha'] * v * v * abs(b) / (2 * GMr)
    return out


if __name__ == '__main__':
    res = []
    for f in sorted(glob.glob('fly_*.dat')):
        try:
            res.append(one(f[:-4]))
        except Exception as e:
            res.append(dict(name=f, error=repr(e)))
    print(json.dumps(res, indent=1))
