import json, sys, numpy as np
from analyze import *
def tracks(name, maxmove=24.):
    a = args(name); L = a['N'] * a['dx']; fu = load(name)
    t = [r['t'] for r in fu]
    live = []   # list of dict(pos, born, last, J)
    allt = []
    for r in fu:
        cur = [(np.array(l[:3]), l[6], l[5]) for l in r['lumps']]   # pos, J40, J25
        used = set(); new = []
        for tr in live:
            best = None; bd = maxmove
            for i, (p, J40, J25) in enumerate(cur):
                if i in used: continue
                d = (p - tr['pos'] + L / 2) % L - L / 2; dd = np.linalg.norm(d)
                if dd < bd: bd = dd; best = i
            if best is not None:
                used.add(best); p, J40, J25 = cur[best]
                tr['pos'] = p; tr['last'] = r['t']; tr['J'].append(J40); tr['n'] += 1; new.append(tr)
            else: allt.append(tr)
        for i, (p, J40, J25) in enumerate(cur):
            if i not in used: new.append(dict(pos=p, born=r['t'], last=r['t'], J=[J40], n=1))
        live = new
    allt += live
    return t, allt, fu
def run(name, T0=None):
    t, trs, fu = tracks(name)
    Tend = t[-1]
    # a track counts as long-lived if it lasted >=1000 (or until end and born >= end-1000 is censored)
    life = [tr['last'] - tr['born'] for tr in trs]
    ll = [tr for tr in trs if tr['last'] - tr['born'] >= 1000 and tr['n'] >= 5]
    Jmax = [max((l[6] for l in r['lumps']), default=0) for r in fu]
    nl = [r['nl'] for r in fu]
    return dict(name=name, ntracks=len(trs), nlong=len(ll), maxlife=max(life) if life else 0,
                Jmax_late=np.mean(Jmax[-5:]), nl_late=np.mean(nl[-5:]), nl_max=max(nl), nl_t=list(zip(t, nl)), Jmax=list(zip(t, Jmax)))
if __name__ == '__main__':
    for n in sys.argv[1:]:
        r = run(n); print(n, 'tracks', r['ntracks'], 'long', r['nlong'], 'maxlife', r['maxlife'], 'nl_max', r['nl_max'], 'nl_late %.1f' % r['nl_late'], 'Jmax_late %.1f' % r['Jmax_late'])
