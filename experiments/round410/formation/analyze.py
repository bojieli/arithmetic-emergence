#!/usr/bin/env python3
import json, glob, os, sys, re
import numpy as np
from scipy.optimize import brentq
R = 'res'
def load(name):
    full = [json.loads(l) for l in open('%s/%s.full.jsonl' % (R, name))]
    return full
def args(name): return json.load(open('%s/%s.args.json' % (R, name)))
def done(name): return os.path.exists('%s/%s.done' % (R, name))
def lightser(name): return [json.loads(l) for l in open('%s/%s.light.jsonl' % (R, name))]
m = 0.4156269377774533
def gamma_pred(k, rho0, c=0.):
    # gamma^2 = rho0 k^2/(k^2+gamma^2) - k^4/(4m^2) + c k^2
    f = lambda g: g * g - (rho0 * k * k / (k * k + g * g) - k ** 4 / (4 * m * m) + c * k * k)
    if f(0) >= 0: return 0.
    return brentq(f, 1e-12, np.sqrt(rho0) * 1.01)
def summary(name, tlate=None):
    a = args(name); fu = load(name)
    t = np.array([r['t'] for r in fu])
    if tlate is None: tlate = t[-1]
    i = int(np.argmin(abs(t - tlate)))
    r = fu[i]
    nbar = (r['N1'] + r['N2'])  # total
    # late-window averages (last 20% of times)
    sel = [x for x in fu if x['t'] >= 0.8 * t[-1]]
    J40 = np.mean([sum(l[6] for l in x['lumps']) for x in sel]) / max(fu[0]['N2'], 1e-30)
    return dict(name=name, t=t[-1], C2s=np.mean([x['C2s'] for x in sel]), F25=np.mean([x['F'] for x in sel]), F40=J40,
                nl=np.mean([x['nl'] for x in sel]), Sc=np.mean([x['Sc32'] for x in sel]), Sc0=fu[0]['Sc32'],
                N2f=fu[-1]['N2'] / fu[0]['N2'], Ef=fu[-1]['E'] / fu[0]['E'], Y0=fu[-1]['Y0'],
                Em0=np.mean([x['Emode'][0] for x in sel]) / fu[0]['E'], dSm=np.mean([x['S'][0] for x in sel]) - fu[0]['S'][0])
if __name__ == '__main__':
    pat = sys.argv[1]
    rows = []
    for f in sorted(glob.glob('%s/%s.full.jsonl' % (R, pat))):
        n = os.path.basename(f)[:-11]
        if not done(n): continue
        rows.append(summary(n))
    for r in rows:
        print('%-34s T %5.0f C2s %6.2f F25 %.3f F40 %.3f nl %5.1f Sc %6.3f (%.3f) N2f %.3f Ef %.4f Y0 %6.3f Em0 %.4f dSm %.3g' % (
            r['name'], r['t'], r['C2s'], r['F25'], r['F40'], r['nl'], r['Sc'], r['Sc0'], r['N2f'], r['Ef'], r['Y0'], r['Em0'], r['dSm']))
