#!/usr/bin/env python3
"""omega_c calibration at high charge. form.py's ball initial condition runs relax_neutral for 12
fixed-point iterations; for the deep branch solutions that iteration DIVERGES (residual grows from
1.1e-4 to 4.5e-3) and wrecks the state (E = 2345 instead of 58.3). The branch solution already solves
the full static problem, so the relaxation is unnecessary: here it is cut to one iteration, and the
initial energy is checked against the solver's own E before anything is measured."""
import sys, json
import numpy as np
f = sys.argv[1]; sys.argv = ['form.py', '--ic', 'ball:%s.npz' % f, '--N', '256', '--dx', '2',
                             '--pin', '1', '--T', '200', '--rho0', '1e-4', '--out', 'cal/c3_' + f]
import form
import cupy as cp
_orig = form.relax_neutral
form.relax_neutral = lambda X, iters=3, skip_massless=False: _orig(X, 1, skip_massless)
d = np.load(f + '.npz'); wtrue = float(d['w']) / form.m; Ntrue = float(d['N']); Etrue = float(d['E'])
X, P = form.make_ic()
r0, _ = form.full(0., X, P)
print('%s  true w/m %.5f N %.3f E %.3f | ic: E %.3f (%.2fx true) N2 %.3f' % (
    f, wtrue, Ntrue, Etrue, r0['E'], r0['E'] / Etrue, r0['N2']), flush=True)
nst = int(round(200 / form.dt)); form.kick(X, P, form.dt / 2)
res = []
for s in range(nst + 1):
    if s % int(round(50 / form.dt)) == 0:
        form.kick(X, P, -form.dt / 2); r, _ = form.full(s * form.dt, X, P); form.kick(X, P, form.dt / 2)
        for l in r['lumps']: res.append((r['t'], l[6], l[8] / (form.m * r['Y0']), r['E'], r['N2'], r['nl']))
    if s == nst: break
    form.drift(P, form.dt, X); form.kick(X, P, form.dt)
if res:
    w = np.array([x[2] for x in res]); J = np.array([x[1] for x in res])
    print('  measured w/(m Y0) = %.5f +- %.5f   J40 = %.2f   bias = %+.2f%%   nl(end) = %d  E(end) %.3f' % (
        w.mean(), w.std(), J.mean(), 100 * (w.mean() / wtrue - 1), res[-1][5], res[-1][3]), flush=True)
    json.dump(dict(f=f, wtrue=wtrue, Ntrue=Ntrue, Etrue=Etrue, wmeas=float(w.mean()), wsd=float(w.std()),
                   J40=float(J.mean()), Eic=r0['E']), open('cal/c3_%s.json' % f, 'w'))
else:
    print('  no lump detected', flush=True)
