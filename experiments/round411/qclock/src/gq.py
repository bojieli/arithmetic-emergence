import numpy as np, glob, sys
# Read-only: gravitational charge Q_tail vs total energy E, and binding vs free threshold,
# for the R411 rotating-solution family (sol*.npz from the R406 boundary-value solver).
# Identity (round405/mass): E_total = Q + dD_R/dt, Q = 4 pi R (1 - Ybar(R)).
# For an EXACTLY periodic object (Y static, psi = u e^{-i w t}) D_R is exactly constant,
# so the prediction is Q = E with no free parameter.
# Free threshold: N * m, m = sqrt(lowest eigenvalue of C = M_2) = mass of a free psi quantum.
B = np.zeros((5, 5)); C = np.zeros((5, 5)); D = np.zeros((5, 5))
for M, kf in ((B, 0), (C, 2), (D, 4)):
    for i in range(5):
        M[i, i] += (4 - 2 * np.cos(2 * np.pi * kf * i / 5.)) / 8
        M[i, (i + 1) % 5] -= 1. / 8
        M[i, (i + 4) % 5] -= 1. / 8
evC = np.linalg.eigvalsh(C); m = np.sqrt(evC.min())
evB = np.linalg.eigvalsh(B)
print('# C eigenvalues', ' '.join('%.8f' % x for x in evC))
print('# free psi quantum mass m = %.10f   (B eigenvalues min %.3e -> massless Y mode)' % (m, evB.min()))
print('%-6s %12s %12s %12s %10s %12s %12s %12s' % ('b', 'w', 'E', 'N', 'w/m', 'Q_tail', 'Q/E-1', '1-E/(N m)'))
rows = []
for fn in sorted(glob.glob('sol*.npz')):
    b = fn[3:-4]
    d = np.load(fn); r = d['r']; Y = d['Y']; u = d['u']
    w = float(d['w']); E = float(d['E']); N = float(d['N'])
    Yb = Y.mean(axis=0)
    # fit the tail Y = 1 - c/r over the outer quarter; also report the spread of 4 pi r (1-Y)
    msk = r > 0.75 * r[-1]
    q_of_r = 4 * np.pi * r[msk] * (1 - Yb[msk])
    Q = 4 * np.pi * r[-1] * (1 - Yb[-1])
    bind = 1 - E / (N * m)
    rows.append((b, w, E, N, Q, Q / E - 1, bind, q_of_r.max() - q_of_r.min()))
    print('%-6s %12.8f %12.8f %12.8f %10.6f %12.8f %12.3e %12.3e' % (b, w, E, N, w / m, Q, Q / E - 1, bind))
print('# tail flatness: max-min of 4 pi r (1-Y) over outer quarter of the grid')
for row in rows:
    print('#   b=%-5s spread %.2e   (relative %.1e)' % (row[0], row[7], row[7] / row[4]))
