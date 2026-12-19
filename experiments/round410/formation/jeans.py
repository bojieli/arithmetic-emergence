import numpy as np, glob, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from growth import *
rows = []
fig, axs = plt.subplots(1, 3, figsize=(15, 4.5), sharey=False)
for ax, rho in zip(axs, ('2.5e-5', '1e-4', '4e-4')):
    kk = np.linspace(0.008, 0.12, 300); ax.plot(kk, [gamma_pred(k, float(rho)) for k in kk], 'k-', label='Jeans prediction (G=1/4pi, no fit)')
    for tag, c, mk in (('revpin', 'C3', 'o'), ('origpin', 'C1', 's'), ('fzpin', 'C0', '^')):
        for s in (1, 2):
            n = 'c3_%s_r%s_s%d' % (tag, rho, s)
            if not done(n): continue
            g = growth(n, (3, 1e-3))
            ax.plot([x[1] for x in g], [x[2] if x[2] == x[2] else 0 for x in g], mk, color=c, label=tag if s == 1 else None, alpha=.8)
            for x in g: rows.append((rho, tag, s, x[0], x[1], x[2], x[3]))
    ax.set_title('rho0=%s' % rho); ax.set_xlabel('k'); ax.set_ylabel('growth rate of delta'); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig('fig/jeans.png', dpi=110)
import json; json.dump(rows, open('jeans_rows.json', 'w'))
# summary: rev, shells within linear range (pred>0 and k<k_J): rel. error
for rho in ('2.5e-5', '1e-4', '4e-4'):
    for tag in ('revpin', 'origpin', 'fzpin'):
        e = [(r[5] - r[6]) / r[6] for r in rows if r[0] == rho and r[1] == tag and r[5] == r[5] and r[6] > 0.3 * np.sqrt(float(rho)) and r[3] <= 5]
        if e: print(rho, tag, 'n=%d rel.err mean %.3f rms %.3f' % (len(e), np.mean(e), np.sqrt(np.mean(np.square(e)))))
