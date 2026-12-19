#!/usr/bin/env python3
import json, glob, os
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from analyze import args, done, m, gamma_pred
from growth import growth
def jl(p): return [json.loads(l) for l in open(p)]

fig, ax = plt.subplots(1, 3, figsize=(16, 4.6))

# (1) growth rate vs absolute prediction
for i, rho in enumerate(('2.5e-5', '1e-4', '4e-4')):
    kk = np.linspace(0.006, 0.13, 400)
    ax[0].plot(kk / np.sqrt(float(rho)) if False else kk, [gamma_pred(k, float(rho)) / np.sqrt(float(rho)) for k in kk],
               '-', color='C%d' % i, label='prediction rho0=%s (no fit)' % rho)
    for tag, mk in (('revpin', 'o'), ('origpin', 's'), ('fzpin', '^')):
        for s in (1, 2):
            n = 'c3_%s_r%s_s%d' % (tag, rho, s)
            if not done(n): continue
            for sh, k, g, gp, npt in growth(n, (3, 1e-3)):
                if g != g: continue
                ax[0].plot(k, g / np.sqrt(float(rho)), mk, color='C%d' % i, mfc='none' if tag != 'revpin' else None, ms=5)
ax[0].set_xlabel('k'); ax[0].set_ylabel('growth rate / sqrt(rho0)')
ax[0].set_title('Jeans growth, absolute prediction (4 pi G = 1)\nfilled o revpin, open s origpin, open ^ noattr', fontsize=9)
ax[0].legend(fontsize=7); ax[0].set_ylim(-0.05, 1.3)

# (2) omega vs charge against the extended R406 branch
br = json.load(open('branchx.json'))
bN = np.array([r['N'] for r in br]); bw = np.array([r['wm'] for r in br])
o = np.argsort(bN); ax[1].plot(bN[o], bw[o], 'k-', lw=2, label='R406 rotating branch (extended)')
ax[1].plot([38.40, 44.48, 51.58], [0.9494, 0.9271, 0.8861], 'k*', ms=12, label='R406 tabulated (pre-registered)')
V40 = 4 * np.pi / 3 * 40 ** 3
for lab, pat, c in (('revpin N=128', 'e6_revpin_*', 'C3'), ('revpin N=256', 'b4_revpin_*', 'C1'),
                    ('noattr control', 's2_fzpin_*', 'C0')):
    J = []; W = []
    for f in sorted(glob.glob('res/%s.full.jsonl' % pat)):
        n = os.path.basename(f)[:-11]
        try: a = args(n)
        except Exception: continue
        L = jl(f)
        if not L: continue
        T = L[-1]['t']; nbar = (L[0]['N1'] + L[0]['N2']) / (a['N'] * a['dx']) ** 3
        for r in L:
            if r['t'] < 0.75 * T: continue
            for l in r['lumps']:
                j = l[6] - nbar * V40
                if j > 5 and 0.2 < l[8] / (m * r['Y0']) < 1.3: J.append(j); W.append(l[8] / (m * r['Y0']))
    if J: ax[1].plot(J, W, '.', color=c, alpha=.25, ms=4, label='%s (n=%d)' % (lab, len(J)))
if os.path.exists('calib.json'):
    cal = json.load(open('calib.json'))
    ax[1].plot([c['Ntrue'] for c in cal], [c['wmeas'] for c in cal], 'rD', ms=8, label='detector applied to branch solutions')
ax[1].set_xscale('log'); ax[1].set_xlabel('charge N (J40 minus uniform background)')
ax[1].set_ylabel('omega / (m Y0)'); ax[1].set_title('rotation frequency vs charge', fontsize=10); ax[1].legend(fontsize=7)

# (3) the 1/r tail
for f, lab, c in (('tl/ball1.0.tail.json', 'R406 ball b=1.0 (E known)', 'k'),
                  ('tl/revpin256.tail.json', 'formed object, revised rule', 'C3'),
                  ('tl/fzpin256.tail.json', 'formed object, noattr control', 'C0')):
    if not os.path.exists(f): continue
    d = json.load(open(f))
    r = np.array(d['r']); p = np.array(d['prof']); E = np.array(d['Eenc'])
    s = (r > 20) & (r < 200)
    ax[2].plot(r[s], (p[s] - d['c']), c + '-' if c == 'k' else '-', color=c, label='measured  %s' % lab)
    ax[2].plot(r[s], -E[s] / (2 * np.pi * r[s]), '--', color=c, label='-E_enc(r)/(2 pi r)')
ax[2].set_xlabel('r'); ax[2].set_ylabel('delta<X^2> (constant removed)')
ax[2].set_title('the 1/r tail in the squared amplitude', fontsize=10); ax[2].legend(fontsize=7)
fig.tight_layout(); fig.savefig('fig/r410_main.png', dpi=120)
print('wrote fig/r410_main.png')
