#!/usr/bin/env python3
# R419 correction: use the FULL energy density as the gravitational source, no thermal discount.
# Compare rho_E = E/L^3 at t=0 with the pre-registered cold source rho_0 = m*nbar, and redo the
# growth-rate prediction with rho_E.
import json, glob, os
import numpy as np
from analyze import args, done, m, gamma_pred
from growth import growth
def jl(p): return [json.loads(l) for l in open(p)]
print('%-30s %-8s %-6s %10s %10s %8s %8s' % ('run', 'rho0', 'sigv', 'rho_E', 'rho_E/rho0', '1+1.5sv^2', 'E/(m N)'))
rows = {}
for pat in ('c3_*', 'c2_*', 's2_*_s1', 'e6_*_s1', 'b4_*_s1'):
    for f in sorted(glob.glob('res/%s.full.jsonl' % pat)):
        n = os.path.basename(f)[:-11]
        if not done(n): continue
        a = args(n); L = a['N'] * a['dx']; A = jl(f)[0]
        rhoE = A['E'] / L ** 3
        rows[n] = (a['rho0'], a['sigv'], rhoE, rhoE / a['rho0'], 1 + 1.5 * a['sigv'] ** 2,
                   A['E'] / (m * (A['N1'] + A['N2'])))
for n, v in sorted(rows.items()):
    if not (n.startswith('c3') or n.endswith('_s1')): continue
    print('%-30s %-8.2g %-6g %10.4e %10.4f %8.4f %8.4f' % (n, v[0], v[1], v[2], v[3], v[4], v[5]))
print()
print('--- growth rates in the COLD runs, predicted from rho_0 (pre-registered) and from rho_E (R419) ---')
print('%-8s %-8s %-6s %-8s %10s %10s %10s %7s %7s' % ('rho0', 'config', 'shell', 'k', 'g_meas', 'g(rho_0)', 'g(rho_E)', 'r0', 'rE'))
agg = {}
for rho in ('2.5e-5', '1e-4', '4e-4'):
    for tag in ('revpin', 'origpin'):
        for s in (1, 2):
            n = 'c3_%s_r%s_s%d' % (tag, rho, s)
            if not done(n): continue
            rE = rows[n][2]
            for sh, k, g, gp, npt in growth(n, (3, 1e-3)):
                if g != g or gp <= 0: continue
                gpE = gamma_pred(k, rE)
                agg.setdefault((rho, tag, sh), []).append((k, g, gp, gpE))
for (rho, tag, sh), v in sorted(agg.items(), key=lambda x: (float(x[0][0]), x[0][1], x[0][2])):
    k = v[0][0]; g = np.mean([x[1] for x in v]); gp = v[0][2]; gpE = v[0][3]
    if sh > 5: continue
    print('%-8s %-8s %-6d %-8.4f %10.5f %10.5f %10.5f %7.3f %7.3f' % (rho, tag, sh, k, g, gp, gpE, g / gp, g / gpE))
print()
for tag in ('revpin', 'origpin'):
    e0 = []; eE = []
    for (rho, t_, sh), v in agg.items():
        if t_ != tag or sh > 5: continue
        for k, g, gp, gpE in v:
            if gp > 0.3 * np.sqrt(float(rho)): e0.append(g / gp - 1); eE.append(g / gpE - 1)
    print('%-8s n=%2d  mean(meas/pred-1): rho_0 %+.4f (rms %.4f)   rho_E %+.4f (rms %.4f)' % (
        tag, len(e0), np.mean(e0), np.sqrt(np.mean(np.square(e0))), np.mean(eE), np.sqrt(np.mean(np.square(eE)))))
