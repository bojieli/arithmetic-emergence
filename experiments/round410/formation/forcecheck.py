# compare form.py force (rev and orig) against a transcription of round406/lift/evolve.cpp grad()/flip() on random 25-vectors
import sys; sys.argv = ['form.py', '--N', '8']
import numpy as np, cupy as cp
import form
T = np.array([[(i == j) - .8 * np.cos(2 * np.pi * (i - j) / 5) for j in range(5)] for i in range(5)])
def flip(x):
    y = np.zeros(25)
    for i in range(0, 25, 5):
        for j in range(5): y[i + j] = sum(T[j][k] * x[i + k] for k in range(5))
    return y
def grad(x):
    b = x * (2 + x); f = np.zeros(25); e = 0
    for j in range(25):
        i, z = j // 5, j % 5
        g = (4 * b[j] - b[(j + 5) % 25] - b[(j + 20) % 25] - b[5 * i + (z + i) % 5] - b[5 * i + (z + 5 - i) % 5]) / 8
        e += b[j] * g / 8; f[j] = (1 + x[j]) * g / 2
    return e, f
def force(Q, mode):
    e, g = grad(Q)
    if mode:
        y = flip(Q); e2, b = grad(y); c = flip(b); g = .5 * (g + c); e = .5 * (e + e2)
    return e, g
rng = np.random.default_rng(3); worst = 0; worstE = 0
for mode in (0, 1):
    form.rev = mode
    for trial in range(5):
        Q = rng.normal(size=25) * 0.4
        N = 8
        X = cp.asarray(np.repeat((1 + Q)[:, None], N ** 3, 1).reshape(25, N, N, N)); P = cp.zeros_like(X)
        form.kick_k(form.grd, form.blk, (X, P, np.int32(N), np.float64(1.), np.float64(form.wl), np.int32(mode), np.int32(0)))
        fk = -P[:, 0, 0, 0].get()
        e, f = force(Q, mode)
        worst = max(worst, abs(fk - f).max() / abs(f).max())
        O = form.diag(X, cp.zeros_like(X)); ed = float(O[0][0, 0, 0]) * 25
        worstE = max(worstE, abs(ed - e) / abs(e))
print('max rel force diff', worst, ' max rel energy diff', worstE)
