import sys, numpy as np
sys.path.insert(0,'/public-tools/dim412')
from radial import Grid, newton, summary, energy
src, targets, outpat = sys.argv[1], [float(a) for a in sys.argv[2].split(',')], sys.argv[3]
d0 = np.load(src)
rs, Ys, us = d0['r'], d0['Y'], d0['u']; w0 = float(d0['w'])
G = Grid(3, 300.0, 0.05)
Y = np.stack([np.interp(G.r, rs, Ys[i]) for i in range(5)], 1)   # -> (n,5)
u = np.stack([np.interp(G.r, rs, us[i]) for i in range(5)], 1)
print("source w=%.8f  -> grid n=%d  r=%.3f..%.3f" % (w0, G.n, G.r[0], G.r[-1]))
s = newton(G, Y, u, w=w0, maxit=200)
if s is None: print("FAILED to re-solve at source w"); sys.exit(1)
print("re-solved at source: " + " ".join("%s=%.8g"%(k,v) for k,v in summary(G,s).items() if k in ('w','J','E','res')))
for wt in targets:
    cur = (s['Y'], s['u']); w = float(s['w']); t = s
    step = 0.0008 if wt > w else -0.0008
    while abs(wt - w) > 1e-9:
        dw = step if abs(step) < abs(wt-w) else (wt - w)
        tt = newton(G, cur[0], cur[1], w=w+dw, maxit=60)
        if tt is None:
            step /= 2
            if abs(step) < 1e-7: print("  stalled approaching %.6f at w=%.6f" % (wt, w)); break
            continue
        cur = (tt['Y'], tt['u']); w += dw; t = tt
    q = summary(G, t)
    if abs(w - wt) > 1e-6: print("  %.6f NOT REACHED (stopped at %.6f)" % (wt, w)); continue
    rout = np.arange(6001)*0.05
    Yo = np.stack([np.interp(rout, G.r, t['Y'][:,i]) for i in range(5)])
    uo = np.stack([np.interp(rout, G.r, t['u'][:,i]) for i in range(5)])
    out = outpat % wt
    np.savez(out, r=rout, Y=Yo, u=uo, w=np.array(w), E=np.array(q['E']), N=np.array(q['J']))
    print("  w=%.6f  J=%.6f  E=%.6f  rms=%.2f  res=%.1e  -> %s" % (w, q['J'], q['E'], q['rms'], q['res'], out))
