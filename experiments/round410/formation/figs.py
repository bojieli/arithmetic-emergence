import glob, os, sys, json, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from analyze import *
cols = {'revpin': 'C3', 'origpin': 'C1', 'fzpin': 'C0', 'revfree': 'C2'}
def series(tag, rho, sv, pre='e6'):
    out = []
    for f in sorted(glob.glob('res/%s_%s_r%s_v%s_s*.full.jsonl' % (pre, tag, rho, sv))):
        n = os.path.basename(f)[:-11]
        if done(n): out.append(load(n))
    return out
def meanser(runs, fn):
    T = min(len(r) for r in runs)
    return np.array([r['t'] for r in runs[0][:T]]), np.array([[fn(r[i]) for i in range(T)] for r in runs])
def fig_main(rho, sv, pre='e6'):
    fig, ax = plt.subplots(2, 3, figsize=(15, 8))
    fns = [('C2s (coarse-grained charge clumping)', lambda r: r['C2s']), ('charge fraction in lumps F40', lambda r: sum(l[6] for l in r['lumps']) / r['N2'] if r['lumps'] else 0),
           ('spatial entropy of charge S_c (32-cubes), per quantum', lambda r: r['Sc32']),
           ('massless-mode energy / E', lambda r: r['Emode'][0] / r['E']), ('Bose entropy of massless modes (nats)', lambda r: r['SB'][0]),
           ('Bose entropy of pair-2 modes (nats)', lambda r: r['SB'][2])]
    for a, (ti, fn) in zip(ax.ravel(), fns):
        for tag in cols:
            rs = series(tag, rho, sv, pre)
            if not rs: continue
            t, y = meanser(rs, fn)
            a.plot(t, y.mean(0), color=cols[tag], label='%s (n=%d)' % (tag, len(rs)))
            if len(rs) > 1: a.fill_between(t, y.min(0), y.max(0), color=cols[tag], alpha=.2)
        a.set_title(ti, fontsize=9); a.set_xlabel('t')
    ax[0, 0].legend(fontsize=8); ax[0, 0].set_yscale('log')
    fig.suptitle('rho0=%s sigma_v=%s' % (rho, sv)); fig.tight_layout()
    fig.savefig('fig/main_r%s_v%s.png' % (rho, sv), dpi=110); plt.close(fig)
if __name__ == '__main__':
    fig_main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'e6')
