# R417: numpy port of round406/matter/matter.cpp (radial, 25-component invariant sector of the R404 continuum equations).
# Produces (a) the rest history X(r,t') for t' in [-TH,TH] used to build exactly boosted initial data,
#          (b) a long rest record of the centre readout (control for the 3D integrator).
# usage: radial.py species [amp=1] [seed=1] [dr=.25] [dt=.05]
import numpy as np, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / 'round408/clocks/src'
B = 25
def neighbours():
    J = np.zeros((4, B), int)
    for x in range(5):
        for z in range(5):
            j = 5 * x + z
            J[:, j] = [(j + 5) % 25, (j + 20) % 25, x * 5 + (z + x) % 5, x * 5 + (z + 5 - x) % 5]
    return J
J = neighbours()
def Mq(q):  # M0 acting on the last axis
    return (4 * q - q[..., J[0]] - q[..., J[1]] - q[..., J[2]] - q[..., J[3]]) * .125
def profile(sp):
    d = np.fromfile(SRC / f'profile{sp}.bin'); n = int(d[8])
    return dict(m=d[0], A=d[1], dx=d[3:8], n=n, psi=d[9:9 + n], s=d[9 + n:9 + 2 * n], kappa=d[0] * d[1] / (4 * np.pi))
def initial(sp, r, amp=1., seed=1.):
    # same formula as matter.cpp: Q = seed*s + b cos(2 pi z l/5), P = m b sin(2 pi z l/5), table step 0.01
    p = profile(sp); k = np.rint(r * 100).astype(int); ok = k < p['n']; kk = np.minimum(k, p['n'] - 1)
    psi = np.where(ok, p['psi'][kk], 0.); s = np.where(ok, p['s'][kk], -p['kappa'] / np.maximum(r, 1e-9))
    x = np.arange(B) // 5; z = np.arange(B) % 5
    b = amp * psi[:, None] * np.sqrt(10 / p['m']) * p['dx'][x][None, :]
    Q = seed * s[:, None] + b * np.cos(2 * np.pi * z * sp / 5)[None, :]
    P = p['m'] * b * np.sin(2 * np.pi * z * sp / 5)[None, :]
    return Q, P
class Radial:
    def __init__(s, sp, amp, seed, dr, rmax):
        s.h = dr; s.N = int(round(rmax / dr)); s.r = dr * np.arange(s.N + 2)
        Q, P = initial(sp, s.r, amp, seed)
        s.u = s.r[:, None] * Q; s.v = s.r[:, None] * P; s.a = np.zeros_like(s.u); s.force()
    def force(s):
        u = s.u; N = s.N; h = s.h; r = s.r[1:N, None]
        X = 1 + u[1:N] / r; g = Mq(X * X - 1)
        left = np.empty_like(u[1:N]); left[1:] = u[0:N - 2]; left[0] = -u[1]   # u[i-2], odd reflection at i=1
        lap = (-left + 16 * (u[0:N - 1] + u[2:N + 1]) - 30 * u[1:N] - u[3:N + 2]) / (12 * h * h)
        s.a[1:N] = lap - (r + u[1:N]) * .5 * g
    def step(s, dt):
        N = s.N
        s.v[1:N] += .5 * dt * s.a[1:N]; s.u[1:N] += dt * s.v[1:N]; s.force(); s.v[1:N] += .5 * dt * s.a[1:N]
    def fields(s, nr):
        # Q,P on r = 0..(nr-1)*h ; r=0 from the even extrapolation (4 f1 - f2)/3
        Q = np.empty((nr, B)); P = np.empty((nr, B)); r = s.r[1:nr, None]
        Q[1:] = s.u[1:nr] / r; P[1:] = s.v[1:nr] / r
        Q[0] = (4 * Q[1] - Q[2]) / 3; P[0] = (4 * P[1] - P[2]) / 3
        return Q, P
if __name__ == '__main__':
    sp = int(sys.argv[1]); amp = float(sys.argv[2]) if len(sys.argv) > 2 else 1.; seed = float(sys.argv[3]) if len(sys.argv) > 3 else amp * amp
    dr = float(sys.argv[4]) if len(sys.argv) > 4 else .25; dt = float(sys.argv[5]) if len(sys.argv) > 5 else .05
    tag = sys.argv[6] if len(sys.argv) > 6 else ''
    TH = 40.; RH = 112.; TL = 330.; every = int(round(.25 / dt)); nr = int(round(RH / dr)) + 1
    # history: forward and backward from the same t=0 data (velocity Verlet is time reversible)
    hist = {}
    for sign in (+1, -1):
        R = Radial(sp, amp, seed, dr, 200.); n = int(round(TH / dt))
        for k in range(n + 1):
            if k % every == 0: hist[sign * (k // every)] = R.fields(nr)
            R.step(sign * dt)
    keys = sorted(hist); t = np.array(keys) * .25
    Q = np.stack([hist[k][0] for k in keys]); P = np.stack([hist[k][1] for k in keys])
    np.savez(HERE / f'hist{sp}{tag}.npz', t=t, r=dr * np.arange(nr), Q=Q.astype(np.float64), P=P.astype(np.float64), amp=amp, seed=seed)
    # long rest record at the centre
    R = Radial(sp, amp, seed, dr, 430.); n = int(round(TL / dt)); rec = []
    e2 = int(round(.5 / dt))
    for k in range(n + 1):
        if k % e2 == 0:
            q, p = R.fields(3); rec.append(np.r_[k * dt, q[0], p[0]])
        R.step(dt)
    np.save(HERE / f'rest{sp}{tag}.npy', np.array(rec))
    print('species', sp, 'history', Q.shape, 'rest record', len(rec))
