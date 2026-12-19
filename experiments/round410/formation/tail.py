#!/usr/bin/env python3
"""Round 410: the 1/r tail in the squared amplitude around formed objects.

Prediction (R413 2.1-2.3 + R419 dilatation identity, no free parameter):
a periodically repeating object of energy E carries a tail  delta<X^2>(r) = -E/(2 pi r).
Equivalently, since <X^2> = rho^2 = (1+phi)^2 ~ 1 + 2 phi and Laplace(phi) = e with 4 pi G = 1,
the whole field obeys   delta<X^2> = -2 phi,  i.e. in Fourier space  (delta<X^2>)_k = 2 e_k / k^2.
Both forms are tested: (A) field-level, against the measured energy density, with no fit;
(B) radial, around the largest object, fitted as A/r + c and compared with A_pred = -E_enc/(2 pi).

usage: tail.py <form.py args...> [--tailR r0 r1]
"""
import sys, os, json
import numpy as np

tR = [30., 120.]
if '--tailR' in sys.argv:
    i = sys.argv.index('--tailR'); tR = [float(sys.argv[i + 1]), float(sys.argv[i + 2])]
    del sys.argv[i:i + 3]
out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'tailrun'
argv = ['form.py'] + sys.argv[1:]
sys.argv = argv
import form
import cupy as cp
N, dx, C, L = form.N, form.dx, form.C, form.L

X, P = form.make_ic()
nst = int(round(form.a.T / form.dt))
form.kick(X, P, form.dt / 2)
for s in range(nst):
    form.drift(P, form.dt, X)
    form.kick(X, P, form.dt)
form.kick(X, P, -form.dt / 2)
print('evolved to T=%g' % form.a.T, flush=True)

O = form.diag(X, P)                    # O[0] energy density, O[1]+O[2] charge density
e = O[0]
n = O[1] + O[2]
S = (X.reshape(C, N, N, N) ** 2).mean(0)        # <X^2>
Etot = float(e.sum()) * dx ** 3
print('E_total = %.6f   N2 = %.6f   mean<X^2> = %.8f' % (Etot, float(O[2].sum()) * dx ** 3, float(S.mean())))

# ---------- (A) field level, no fit ----------
K2 = form.K2.copy(); K2[0, 0, 0] = 1.
pred = cp.fft.ifftn(-2 * cp.fft.fftn(e) / K2).real   # (dX^2)_k = 2 phi_k = -2 e_k/k^2
pred -= pred.mean()
meas = S - S.mean()
# restrict to the region outside object cores, where the linear (far-field) relation should hold
ns = cp.fft.ifftn(cp.fft.fftn(n) * form.gauss).real
nbar = float(n.mean())
far = ns < 2 * nbar
a_ = meas[far].ravel(); b_ = pred[far].ravel()
a_ = a_ - a_.mean(); b_ = b_ - b_.mean()
slope = float((a_ * b_).sum() / (b_ * b_).sum())
corr = float((a_ * b_).sum() / cp.sqrt((a_ * a_).sum() * (b_ * b_).sum()))
print('FIELD TEST (far region, %.1f%% of volume): measured = %.4f x predicted,  corr = %.4f' % (
    100 * float(far.mean()), slope, corr))
aa = meas.ravel() - meas.mean(); bb = pred.ravel() - pred.mean()
print('FIELD TEST (whole box):                   measured = %.4f x predicted,  corr = %.4f' % (
    float((aa * bb).sum() / (bb * bb).sum()), float((aa * bb).sum() / cp.sqrt((aa * aa).sum() * (bb * bb).sum()))))

# ---------- (B) radial tail about the largest object ----------
mx = float(ns.max())
idx = int(cp.argmax(ns)); ci = np.unravel_index(idx, (N, N, N))
g = (cp.arange(N) - 0) * dx
def off(c):
    d = (cp.arange(N) - c) * dx
    return (d + L / 2) % L - L / 2
r = cp.sqrt(off(ci[0])[:, None, None] ** 2 + off(ci[1])[None, :, None] ** 2 + off(ci[2])[None, None, :] ** 2)
nb = 60
edges = cp.linspace(0, L / 2, nb + 1)
bi = cp.clip(cp.searchsorted(edges, r.ravel()) - 1, 0, nb - 1)
cnt = cp.bincount(bi, minlength=nb)
prof = cp.bincount(bi, weights=meas.ravel(), minlength=nb) / cp.maximum(cnt, 1)
eprof = cp.bincount(bi, weights=e.ravel(), minlength=nb) / cp.maximum(cnt, 1)
nprof = cp.bincount(bi, weights=n.ravel(), minlength=nb) / cp.maximum(cnt, 1)
# enclosed energy above background
ebg = float(e.mean())
Eenc = cp.cumsum(cp.bincount(bi, weights=(e - ebg).ravel(), minlength=nb)) * dx ** 3
rc = ((edges[:-1] + edges[1:]) / 2).get()
pr = prof.get(); Ee = Eenc.get(); ep = eprof.get(); npf = nprof.get()
sel = (rc >= tR[0]) & (rc <= tR[1])
Amat = np.vstack([1 / rc[sel], np.ones(sel.sum())]).T
A, c0 = np.linalg.lstsq(Amat, pr[sel], rcond=None)[0]
Eref = Ee[np.argmin(abs(rc - tR[0]))]
print('RADIAL TEST about largest object at %s (n_s/nbar = %.1f)' % (str(ci), mx / nbar))
print('  fit  delta<X^2> = A/r + c over r in [%g,%g]:  A = %.4f   c = %.5f' % (tR[0], tR[1], A, c0))
print('  predicted A = -E_enc(<%g)/(2 pi) = %.4f    (E_enc = %.3f)   ratio = %.4f' % (
    tR[0], -Eref / (2 * np.pi), Eref, A / (-Eref / (2 * np.pi)) if Eref else float('nan')))
print('  r        <X^2>-mean    E_enc      e(r)        n(r)/nbar   -E_enc/(2 pi r)')
for i in range(nb):
    if rc[i] > L / 2 * 0.95: break
    print('  %7.2f  %11.3e  %9.3f  %10.3e  %9.3f  %13.3e' % (
        rc[i], pr[i], Ee[i], ep[i], npf[i] / nbar, -Ee[i] / (2 * np.pi * rc[i])))
json.dump(dict(r=rc.tolist(), prof=pr.tolist(), Eenc=Ee.tolist(), e=ep.tolist(), n=npf.tolist(),
               A=float(A), c=float(c0), Etot=Etot, slope_far=slope, corr_far=corr,
               args=vars(form.a)), open(out + '.tail.json', 'w'))
print('wrote %s.tail.json' % out)
