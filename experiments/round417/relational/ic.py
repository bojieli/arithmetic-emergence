# R417: build initial data for sim3d.  Rest packets use the matter.cpp formula; moving packets are EXACT Lorentz boosts
# of the radial rest solution, sampled from hist{sp}.npz at (r' , t') = (sqrt(x^2+y^2+g^2 w^2), -g v w).
# usage: ic.py name h dt T order  xlo xhi ylo yhi wlo whi   sp,x,y,w,v  [sp,x,y,w,v ...]
import numpy as np, sys
from pathlib import Path
from scipy.ndimage import map_coordinates
from radial import profile, initial
HERE = Path(__file__).resolve().parent
RCUT = 100.
def dr4(Q, dr):
    # d/dr on the radial grid, 4th order, using evenness in r at the origin
    E = np.concatenate([Q[:, 2:0:-1], Q, Q[:, -1:], Q[:, -1:]], axis=1)
    return (E[:, :-4] - 8 * E[:, 1:-3] + 8 * E[:, 3:-1] - E[:, 4:]) / (12 * dr)
def packet(sp, X, Y, Z, v, hist=None):
    p = profile(sp)
    if v == 0:
        r = np.sqrt(X * X + Y * Y + Z * Z); Q, P = initial(sp, r.ravel(), 1., 1.)
        return Q.reshape(r.shape + (25,)), P.reshape(r.shape + (25,))
    g = 1 / np.sqrt(1 - v * v); wp = g * Z; tp = -g * v * Z; r = np.sqrt(X * X + Y * Y + wp * wp)
    H = np.load(HERE / f'hist{sp}.npz') if hist is None else hist
    t = H['t']; rr = H['r']; dr = rr[1] - rr[0]; dtt = t[1] - t[0]
    Q = np.empty(r.shape + (25,)); P = np.empty(r.shape + (25,))
    tail = -p['kappa'] / np.maximum(r, 1e-9); dtail = p['kappa'] / np.maximum(r, 1e-9) ** 2
    Q[...] = tail[..., None]; P[...] = (-g * v * (wp / np.maximum(r, 1e-9)) * dtail)[..., None]
    m = r < RCUT
    assert np.abs(tp[m]).max() < t[-1] - 2 * dtt, 'history too short'
    co = np.array([(tp[m] - t[0]) / dtt, r[m] / dr]); cosr = wp[m] / np.maximum(r[m], 1e-9)
    HQ = H['Q']; HP = H['P']
    for j in range(25):
        q = map_coordinates(HQ[:, :, j], co, order=3, mode='nearest')
        pt = map_coordinates(HP[:, :, j], co, order=3, mode='nearest')
        qr = map_coordinates(dr4(HQ[:, :, j], dr), co, order=3, mode='nearest')
        Q[..., j][m] = q; P[..., j][m] = g * (pt - v * cosr * qr)
    return Q, P
if __name__ == '__main__':
    name = sys.argv[1]; h, dt, T = map(float, sys.argv[2:5]); order = int(sys.argv[5])
    xlo, xhi, ylo, yhi, wlo, whi = map(float, sys.argv[6:12])
    pk = [tuple(float(x) for x in s.split(',')) for s in sys.argv[12:]]
    ax = [lo + h * np.arange(int(round((hi - lo) / h)) + 1) for lo, hi in ((xlo, xhi), (ylo, yhi), (wlo, whi))]
    nx, ny, nw = map(len, ax)
    Q = np.zeros((nx, ny, nw, 25)); P = np.zeros_like(Q)
    X, Y, Z = np.meshgrid(*ax, indexing='ij')
    lines = []; src = []
    for sp, x0, y0, w0, v in pk:
        sp = int(sp); q, p = packet(sp, X - x0, Y - y0, Z - w0, v); Q += q; P += p
        ix = int(round((x0 - xlo) / h)); iy = int(round((y0 - ylo) / h))
        assert abs(ax[0][ix] - x0) < 1e-9 and abs(ax[1][iy] - y0) < 1e-9, 'packet axis must lie on grid points'
        lines.append((ix, iy)); src.append((x0, y0, w0, v, profile(sp)['kappa']))
    with open(HERE / f'{name}.par', 'w') as f:
        f.write(f'{nx} {ny} {nw} {h} {dt} {T} 0.5 {order} 16 0.25 {xlo} {ylo} {wlo}\n{len(src)}\n')
        for s in src: f.write(' '.join(repr(float(x)) for x in s) + '\n')
        f.write(f'{len(lines)}\n'); [f.write(f'{a} {b}\n') for a, b in lines]
    with open(HERE / f'{name}.ic', 'wb') as f: Q.tofile(f); P.tofile(f)
    np.savez(HERE / f'{name}.meta.npz', w=ax[2], pk=np.array(pk), h=h, dt=dt, T=T, order=order)
    print(name, Q.shape, 'bytes', Q.nbytes * 2)
