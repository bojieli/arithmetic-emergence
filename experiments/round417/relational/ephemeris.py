# R417 claim 3 check: the external time is a functional of the unparametrised phase-space orbit and the kinetic form.
# Radial 25-component run; snapshots (Q,P) are stored WITHOUT their time labels; elapsed time between consecutive
# snapshots is reconstructed as  int P.dQ / P.P  (midpoint rule), i.e. Jacobi/ephemeris time dt = |dQ| / sqrt(2(E-U)).
import numpy as np
from radial import Radial
out = []
for sp in (1, 2):
    for every in (8, 4, 2, 1):           # snapshot spacing = every*0.05
        R = Radial(sp, 1., 1., .25, 200.); dt = .05; T = 100.; n = int(round(T / dt)); snaps = []
        for k in range(n + 1):
            if k % every == 0: snaps.append((R.u.copy(), R.v.copy()))
            R.step(dt)
        est = [0.]
        for (u0, v0), (u1, v1) in zip(snaps[:-1], snaps[1:]):
            vm = .5 * (v0 + v1); est.append(est[-1] + (vm * (u1 - u0)).sum() / (vm * vm).sum())
        est = np.array(est); true = every * dt * np.arange(len(snaps))
        s = 'species %d snapshot spacing %.2f : reconstructed elapsed time %.6f (true %.1f), max |t_est - t| = %.2e' % (sp, every * dt, est[-1], true[-1], np.abs(est - true).max())
        print(s); out.append(s)
open('ephemeris.txt', 'w').write('\n'.join(out) + '\n')
