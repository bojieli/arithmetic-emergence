#!/usr/bin/env python3
"""Reduce round409 flyby/solo .dat files.  Run on the compute host.

Column layout written by flyby.cu (389 columns):
  0            : t
  1+j          : u[j], j=0..95     (u[10] total energy; u[64+2k]/u[65+2k] field shell sum/count)
  B=97+73*(2*body+window) : cy, cw, dy, dw, it, then ex[0..67]
    ex[1]=ac(2R) ex[3]=E(2R) ex[42]=py(2R) ex[43]=pw(2R) ex[44]=px(2R) ex[49]=E(3R)
    ex[51+2k],ex[52+2k] : transverse ring sum/count, r_perp in [25,35),[35,45),[45,55),[55,65)
    ex[59+2k],ex[60+2k] : longitudinal band sum/count, |dw| in the same four bands
  body 0 = mover, body 1 = source (all-zero block when that body is absent)
"""
import numpy as np, sys, glob, json, os

SHELL_LO = [30, 50, 70, 90, 110, 130, 170, 210]
BAND_LO = [25, 35, 45, 55]


def base(body, window):
    return 97 + 73 * (2 * body + window)


def load(name):
    z = np.loadtxt(name + '.dat')
    assert z.ndim == 2 and z.shape[1] == 389, (name, z.shape)
    return z


def ringvals(z, body, window, rows, off):
    """mean field in each of the four bands, averaged over `rows`."""
    b = base(body, window)
    out = []
    for k in range(4):
        s = z[rows, b + 5 + off + 2 * k].sum()
        c = z[rows, b + 5 + off + 1 + 2 * k].sum()
        out.append(s / c if c > 0 else float('nan'))
    return out


def geom_factor(lo, hi, half, gamma, transverse=True):
    """lattice average of 1/r' over the band, r'^2 = rp^2+gamma^2 dw^2 (transverse)
    or rp^2*? ; returns mean(1/r') and mean(1/r_coord)."""
    g1 = []
    g2 = []
    rng = range(-80, 81)
    for dx in rng:
        for dy in rng:
            rp = np.hypot(dx, dy)
            for dw in range(-half, half + 1):
                if transverse:
                    ok = lo <= rp < hi and abs(dw) <= half
                    coord = rp
                    rpr = np.hypot(rp, gamma * dw)
                else:
                    ok = lo <= abs(dw) < hi and rp <= half
                    coord = abs(dw)
                    rpr = np.hypot(rp, gamma * dw)
                if ok and coord > 0:
                    g1.append(1.0 / rpr)
                    g2.append(1.0 / coord)
    return float(np.mean(g1)), float(np.mean(g2))


def solo(name, body=0):
    z = load(name)
    t = z[:, 0]
    b = base(body, 0)
    cw, cy, it = z[:, b + 1], z[:, b], z[:, b + 4]
    e2 = z[:, b + 5 + 3]
    ac2 = z[:, b + 5 + 1]
    n = len(t)
    lo, hi = int(n * 0.55), n
    sp = np.polyfit(t[lo:hi], cw[lo:hi], 1)[0]
    res = dict(name=name, rows=n, tmax=float(t[-1]), speed=float(sp),
               speed_early=float(np.polyfit(t[1:n // 3], cw[1:n // 3], 1)[0]),
               E2R_0=float(e2[0]), E2R_end=float(e2[-1]), retention=float(e2[-1] / e2[0]),
               ac_retention=float(ac2[-1] / ac2[0]), maxit=int(it[lo:hi].max()),
               Etot_0=float(z[0, 11]), Etot_end=float(z[-1, 11]),
               ydrift=float(cy[-1] - cy[0]),
               rings_T=ringvals(z, body, 0, range(lo, hi), 51 - 0),
               rings_L=ringvals(z, body, 0, range(lo, hi), 59 - 0))
    # global shells (field around the box centre; meaningful for a resting source only)
    sh = []
    for k in range(8):
        s, c = z[-1, 65 + 2 * k], z[-1, 66 + 2 * k]
        sh.append(float(s / c) if c > 0 else float('nan'))
    res['shells_end'] = sh
    sh0 = []
    for k in range(8):
        s, c = z[0, 65 + 2 * k], z[0, 66 + 2 * k]
        sh0.append(float(s / c) if c > 0 else float('nan'))
    res['shells_0'] = sh0
    return res


def fly(name, b_imp, w0):
    z = load(name)
    t = z[:, 0]
    out = dict(name=name, b=b_imp, w0=w0, rows=len(t), tmax=float(t[-1]),
               Etot_0=float(z[0, 11]), Etot_end=float(z[-1, 11]))
    for body, tag in ((0, 'mov'), (1, 'src')):
        B = base(body, 0)
        if np.all(z[:, B:B + 5] == 0):
            continue
        cy, cw, it = z[:, B], z[:, B + 1], z[:, B + 4]
        e2 = z[:, B + 5 + 3]
        out[tag] = dict(cy=cy.tolist(), cw=cw.tolist(),
                        py=z[:, B + 5 + 42].tolist(), pw=z[:, B + 5 + 43].tolist(),
                        px=z[:, B + 5 + 44].tolist(), E2R=e2.tolist(),
                        maxit=int(it.max()), retention=float(e2[-1] / e2[0]))
        B1 = base(body, 1)
        out[tag + '_w1_cy'] = z[:, B1].tolist()
        out[tag + '_w1_cw'] = z[:, B1 + 1].tolist()
    out['t'] = t.tolist()
    return out


def angle(t, cw, cy, b_imp, w0, frac=0.7):
    """slopes dy/dw over the matched outer windows |cw| in [frac*w0, w0].
    The identical window is applied to the predicted trajectories, so this is a
    window-defined deflection, not an asymptotic angle."""
    lim = frac * w0
    inn = (cw <= -lim) & (cw >= -w0 - 1)
    outw = (cw >= lim)
    if inn.sum() < 5 or outw.sum() < 5:
        return None
    si = np.polyfit(cw[inn], cy[inn], 1)[0]
    so = np.polyfit(cw[outw], cy[outw], 1)[0]
    return dict(slope_in=float(si), slope_out=float(so),
                alpha=float(np.arctan(si) - np.arctan(so)),
                n_in=int(inn.sum()), n_out=int(outw.sum()))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'solo':
        rows = [solo(n[:-4]) for n in sorted(glob.glob('solo_*.dat'))]
        rows += [solo(n[:-4]) for n in sorted(glob.glob('src_only.dat'))]
        print(json.dumps(rows, indent=1))
    elif mode == 'geom':
        g = {}
        for lo in BAND_LO:
            for gam in [1.0, 1.1, 1.2, 1.3]:
                g[f'T_{lo}_{gam}'] = geom_factor(lo, lo + 10, 5, gam, True)
        print(json.dumps(g, indent=1))
    else:
        out = []
        for n in sorted(glob.glob('fly_*.dat')):
            nm = n[:-4]
            args = open(nm + '.args').read().split()
            bi, w0 = float(args[14]), abs(float(args[15]))
            d = fly(nm, bi, w0)
            for tag in ('mov', 'src'):
                if tag in d:
                    a = angle(np.array(d['t']), np.array(d[tag]['cw']),
                              np.array(d[tag]['cy']), bi if tag == 'mov' else 1.0, w0)
                    d[tag + '_angle'] = a
            out.append(d)
        print(json.dumps(out))
