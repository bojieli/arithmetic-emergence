"""Decisive clock test: a BOUND packet in a strictly uniform Phi.

No gradient, no fall, no change of position, so the only thing measured is the internal oscillation rate of the
bound state.  The exact predictions are the V2 gate values, which a k = 0 plane wave of the same species already
reproduces to 1e-4:

    pmode 0  omega/omega_0 = sqrt((1+4Phi)(1-2Phi))   =>  Z = (dw/w)/Phi -> 1
    pmode 1  omega/omega_0 = sqrt(1-2Phi)             =>  Z -> -1
    pmode 2  omega/omega_0 = sqrt(1+4Phi)             =>  Z -> 2

If the bound packet reproduces these, the 20-30% deficits seen in the inhomogeneous runs come from the Phi
gradient or from the fall.  If it does not, the deficit is a property of the bound state itself (prepared at the
Phi = 0 equilibrium profile and therefore breathing by a relative amount of order Phi once Phi is switched on).
"""
import json, math, sys
from pathlib import Path
import numpy as np

OUT = Path('out')
PAT = sys.argv[1] if len(sys.argv) > 1 else 'u'    # 'u' = placed packet, 'f' = momentum-mapped packet
CL = {'u4,5': (69, 70), 'u8,9 axis': (73, 74), 'L40 u4,5': (89, 90)}
WIN = (20.0, 420.0)


def phase(z, c):
    return np.unwrap(np.arctan2(z[:, c[1]], z[:, c[0]]))


def load(n):
    z = np.loadtxt(str(OUT / (n + '.dat')))
    return z


rows = []
ctrl = {}
for f in sorted(OUT.glob(PAT + '_*.json')):
    j = json.loads(f.read_text())
    if abs(j.get('unif', 0.0)) < 1e-12:
        ctrl[j['name'].split('_')[1]] = j['name']
for f in sorted(OUT.glob(PAT + '_*.json')):
    j = json.loads(f.read_text())
    u = j.get('unif', 0.0)
    if abs(u) < 1e-12:
        continue
    sp = j['name'].split('_')[1]
    if sp not in ctrl:
        continue
    try:
        z, z0 = load(j['name']), load(ctrl[sp])
    except Exception as e:
        print('skip', j['name'], e); continue
    n = min(len(z), len(z0))
    z, z0 = z[:n], z0[:n]
    t = z[:, 0]
    m = (t >= WIN[0]) & (t <= WIN[1])
    r = dict(name=j['name'], sp=sp, unif=u, pmode=j['pmode'])
    for tag, c in CL.items():
        dp = phase(z, c) - phase(z0, c)
        s0 = np.polyfit(t[m], phase(z0, c)[m], 1)[0]
        a = np.polyfit(t[m], dp[m], 1)
        r['Z_' + tag] = (a[0] / s0) / u
        r['res_' + tag] = float(np.abs(dp[m] - np.polyval(a, t[m])).max())
    rows.append(r)

PRED = {0: 1.0, 1: -1.0, 2: 2.0}
print('== bound packet in a uniform Phi: Z = (delta omega/omega)/Phi')
hh = '%-34s %7s %3s %9s %9s %9s %9s %8s'
print(hh % ('run', 'Phi', 'pm', 'pred', 'Z(u4,5)', 'Z(axis)', 'Z(L40)', 'resid'))
for r in sorted(rows, key=lambda r: (r['sp'], r['pmode'], r['unif'])):
    print(hh % (r['name'], '%.4f' % r['unif'], r['pmode'], '%.3f' % PRED[r['pmode']],
                '%.5f' % r['Z_u4,5'], '%.5f' % r['Z_u8,9 axis'], '%.5f' % r['Z_L40 u4,5'],
                '%.1e' % r['res_u4,5']))
# superposition check
for sp in sorted(set(r['sp'] for r in rows)):
    for u in sorted(set(r['unif'] for r in rows if r['sp'] == sp)):
        d = {r['pmode']: r['Z_u4,5'] for r in rows if r['sp'] == sp and abs(r['unif'] - u) < 1e-12}
        if set(d) >= {0, 1, 2}:
            print('%s Phi=%.4f: pm1+pm2 = %.5f vs pm0 = %.5f  (superposition %s)'
                  % (sp, u, d[1] + d[2], d[0],
                     'holds' if abs(d[1] + d[2] - d[0]) < 0.03 * abs(d[0]) else 'FAILS'))
