#!/usr/bin/env python3
import json, glob, os
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from analyze import args, done, m, gamma_pred
from growth import growth
def jl(p): return [json.loads(l) for l in open(p)]
fig, ax = plt.subplots(1, 3, figsize=(16.5, 4.8))

# (1) growth rate vs absolute prediction
for i, rho in enumerate(('2.5e-5', '1e-4', '4e-4')):
    kk = np.linspace(0.006, 0.13, 400); R = float(rho)
    ax[0].plot(kk, [gamma_pred(k, R) / np.sqrt(R) for k in kk], '-', color='C%d' % i,
               label='prediction rho0=%s (no fit)' % rho)
    for tag, mk, fc in (('revpin', 'o', None), ('origpin', 's', 'none'), ('fzpin', '^', 'none')):
        for s in (1, 2):
            n = 'c3_%s_r%s_s%d' % (tag, rho, s)
            if not done(n): continue
            for sh, k, g, gp, npt in growth(n, (3, 1e-3)):
                if g == g: ax[0].plot(k, g / np.sqrt(R), mk, color='C%d' % i, mfc=fc, ms=5)
ax[0].set_xlabel('k'); ax[0].set_ylabel('growth rate / sqrt(rho0)'); ax[0].set_ylim(-0.05, 1.3)
ax[0].set_title('P1: Jeans growth against the absolute prediction\n(G=1/(4 pi rho0^2), massless, c=0)\nfilled o revpin, open s origpin, open ^ noattr', fontsize=8.5)
ax[0].legend(fontsize=7, loc='lower left')

# (2) omega vs charge against the extended R406 branch
br = json.load(open('branchx.json')); bN = np.array([r['N'] for r in br]); bw = np.array([r['wm'] for r in br])
o = np.argsort(bN)
ax[1].plot(bN[o], bw[o], 'k-', lw=2, zorder=5, label='R406 rotating branch, extended here')
ax[1].plot([38.40, 44.48, 51.58], [0.9494, 0.9271, 0.8861], 'k*', ms=14, zorder=6, label='R406 tabulated (pre-registered)')
V40 = 4 * np.pi / 3 * 40 ** 3
for lab, pat, c in (('revpin N=128', 'e6_revpin_*', 'tab:red'), ('revpin N=256', 'b4_revpin_*', 'tab:orange'),
                    ('noattr control', 's2_fzpin_*', 'tab:blue')):
    J, W = [], []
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
    if J: ax[1].plot(J, W, '.', color=c, alpha=.2, ms=4, label='%s (n=%d)' % (lab, len(J)))
cal = [json.load(open(p)) for p in sorted(glob.glob('cal/c3_*.json'))]
if cal:
    ax[1].plot([c['Ntrue'] for c in cal], [c['wmeas'] for c in cal], 'gD', ms=9, zorder=7,
               label='same detector applied to branch solutions')
ax[1].set_xscale('log'); ax[1].set_xlabel('charge (J40 minus uniform background)')
ax[1].set_ylabel('omega / (m Y0)'); ax[1].set_ylim(0.2, 1.15)
ax[1].set_title('P2: do the objects that form sit on the R406 branch?', fontsize=9.5); ax[1].legend(fontsize=7, loc='lower left')

# (3) the 1/r tail: 2 pi |A(r0)| against the energy enclosed within r0. Prediction is the line at 1.
for f, lab, c in (('tl/ball1.0.tail.json', 'R406 ball b=1.0, E known (validation)', 'k'),
                  ('tl/revpin_sparse.tail.json', 'formed object, revised rule, sparse box', 'tab:red'),
                  ('tl/revpin256.tail.json', 'formed objects, revised rule, crowded box', 'tab:orange'),
                  ('tl/fzpin256.tail.json', 'formed object, noattr control', 'tab:blue')):
    if not os.path.exists(f): continue
    d = json.load(open(f)); r = np.array(d['r']); p = np.array(d['prof']); E = np.array(d['Eenc'])
    xs, ys = [], []
    for r0 in np.arange(20, 140, 4.0):
        hi = min(3 * r0, 0.72 * r[-1]); sel = (r >= r0) & (r <= hi)
        if sel.sum() < 5: continue
        A, cc = np.linalg.lstsq(np.vstack([1 / r[sel], np.ones(sel.sum())]).T, p[sel], rcond=None)[0]
        Ee = float(np.interp(r0, r, E))
        if Ee > 0: xs.append(r0); ys.append(2 * np.pi * abs(A) / Ee)
    ax[2].plot(xs, ys, '-', color=c, lw=2, label=lab)
ax[2].axhline(1.0, color='0.3', ls='--', lw=1, label='prediction  2 pi |A| = E_enc  (no free parameter)')
ax[2].set_yscale('log'); ax[2].set_ylim(2e-4, 4)
ax[2].set_xlabel('aperture radius r0 (fit over [r0, 3 r0])')
ax[2].set_ylabel('energy implied by the 1/r tail  /  energy enclosed')
ax[2].set_title('A3: the parameter-free 1/r tail in the squared amplitude', fontsize=9.5)
ax[2].legend(fontsize=6.5, loc='lower right')
fig.tight_layout(); fig.savefig('fig/r410_main.png', dpi=120); print('wrote fig/r410_main.png')
