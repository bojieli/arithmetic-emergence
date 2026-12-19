#!/usr/bin/env python3
"""Extend the R406 rotating-bound-state branch to the charges that actually form in round 410.

Same BVP as round406/lift/solve.py, but parameterised directly by the rotation frequency w
(solve.py set w = m - 3/tb*amp^2 from a perturbative formula and needed source2/profile20.bin,
which no longer exists). Continuation starts from round406's stored solutions sol1.0/sol1.2.npz,
which fixes the branch, and marches w downward. First two rows reproduce R406 as a check.

Outputs branchx.json: list of (w, w/m, N, E, 1-E/(mN), rms radius, Y(0), max u).
"""
import json, sys
import numpy as np
from scipy.integrate import solve_bvp, simpson

x = np.arange(5); U = np.roll(np.eye(5), 1, axis=1)
def M(k): return (np.diag(4 - 2 * np.cos(2 * np.pi * k * x / 5)) - U - U.T) / 8
B, C, D = M(0), M(2), M(4)
m = float(np.sqrt(np.linalg.eigvalsh(M(2))[0]))

def acc(Y, u):
    a = B @ ((Y * Y + u * u) / 2); b = C @ (Y * u)
    return Y * a + u * b, u * a + Y * b + u * (D @ (u * u)) / 4

def solve_at(w, R, guess_r, guess_y, tol=2e-8, nodes=20000):
    r = np.linspace(0, R, max(int(R * 2 + 1), guess_r.size))
    y = np.array([np.interp(r, guess_r, g, right=g[-1]) for g in guess_y])
    def eq(t, yy):
        a, b = acc(yy[:5], yy[5:10])
        return np.vstack([yy[10:], a, b - w * w * yy[5:10]])
    def bc(l, h): return np.r_[l[10:], h[10:15] + (h[:5] - 1) / R, h[5:10]]
    sol = solve_bvp(eq, bc, r, y, S=np.diag([0.] * 10 + [-2.] * 10), tol=tol, max_nodes=nodes)
    if not sol.success: return None
    rr = np.linspace(0, R, int(20 * R + 1))
    Y, u, dY, du = np.split(sol.sol(rr), 4)
    def integral(v): return simpson(4 * np.pi * rr * rr * v.mean(0), x=rr)
    a = (Y * Y + u * u) / 2
    V = (a * (B @ a) + Y * u * (C @ (Y * u)) + u * u * (D @ (u * u)) / 8) / 2
    Q = 4 * np.pi * R * (1 - Y[:, -1].mean())
    E = integral((w * w * u * u + du * du + dY * dY) / 2 + V) + Q ** 2 / (8 * np.pi * R)
    N = w * integral(u * u)
    rms = np.sqrt(integral(u * u * rr * rr) * w / N) if N > 0 else np.nan
    return dict(w=w, wm=w / m, N=N, E=E, bind=1 - E / (m * N), rms=rms, Y0=float(Y[:, 0].mean()),
                umax=float(u.max()), sol=np.vstack([Y, u, dY, du]), r=rr, R=R, nodes=sol.x.size,
                res=float(sol.rms_residuals.max()))

seed = np.load(sys.argv[1] if len(sys.argv) > 1 else 'sol1.2.npz')
g = np.vstack([seed['Y'], seed['u']])
g = np.vstack([g, np.gradient(g, seed['r'], axis=1)])
cur = dict(r=seed['r'], sol=g, R=float(seed['r'][-1]))
w0 = float(seed['w'])
print('seed  w=%.8f  w/m=%.5f  stored N=%.4f E=%.4f  R=%.0f' % (w0, w0 / m, seed['N'], seed['E'], cur['R']))

rows = []
w = w0
R = cur['R']
dw = 0.002
fails = 0
while w / m > 0.33 and fails < 6:
    s = solve_at(w, R, cur['r'], cur['sol'])
    if s is None:
        dw /= 2.; fails += 1
        w = rows[-1]['w'] - dw if rows else w0 - dw
        print('  retry with dw=%.5f at w/m=%.4f' % (dw, w / m), flush=True)
        continue
    fails = 0
    rows.append({k: v for k, v in s.items() if k not in ('sol', 'r')})
    print('w/m %.5f  N %10.3f  E %10.3f  bind %7.4f  rms_r %7.2f  Y(0) %.4f  umax %.3f  nodes %d res %.1e' % (
        s['wm'], s['N'], s['E'], s['bind'], s['rms'], s['Y0'], s['umax'], s['nodes'], s['res']), flush=True)
    cur = dict(r=s['r'], sol=s['sol'], R=R)
    # grow the box when the object grows, shrink dw when N moves fast
    if s['rms'] > 0.25 * R: R = min(R * 1.5, 3000.)
    if len(rows) > 1:
        rel = abs(rows[-1]['N'] - rows[-2]['N']) / rows[-2]['N']
        if rel > 0.12: dw = max(dw / 2, 1e-5)
        elif rel < 0.03: dw = min(dw * 1.4, 0.004)
    w -= dw
json.dump(rows, open('branchx.json', 'w'))
print('wrote branchx.json with %d points; N range %.1f .. %.1f' % (
    len(rows), min(r['N'] for r in rows), max(r['N'] for r in rows)))
