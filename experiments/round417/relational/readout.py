# R417: clock readouts from sim3d centre-line dumps.
import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from radial import profile
HERE = Path(__file__).resolve().parent
def weights(sp):
    p = profile(sp); x = np.arange(25) // 5; z = np.arange(25) % 5
    return p['dx'][x] * np.exp(-2j * np.pi * sp * z / 5), p['m']
def load(name):
    M = np.load(HERE / f'{name}.meta.npz'); w = M['w']; pk = M['pk']; nl = len(pk); nw = len(w)
    raw = np.fromfile(HERE / f'{name}.out', dtype=np.float32)
    nt = raw.size // (nl * 2 * nw * 25); raw = raw[:nt * nl * 2 * nw * 25].reshape(nt, nl, 2, nw, 25).astype(float)
    return dict(w=w, pk=pk, t=0.5 * np.arange(nt), Q=raw[:, :, 0], P=raw[:, :, 1], h=float(M['h']))
def clock(run, l, win=30., gam=None):
    """Readout of packet l: centre track w_c(t) (iterated |c|^2 centroid in a +-win window, c = carrier amplitude, a
    Lorentz scalar field), unwrapped phase of m c + i p_c/gamma at the centre, |c| and cell-mean field at the centre."""
    sp, x0, y0, w0, v = run['pk'][l]; sp = int(sp); wg, m = weights(sp); w = run['w']; t = run['t']
    g = 1 / np.sqrt(1 - v * v) if gam is None else gam
    c = run['Q'][:, l] @ wg; pc = run['P'][:, l] @ wg; mf = run['Q'][:, l].mean(-1)
    wc = np.empty(len(t)); u = np.empty(len(t), complex); cm = np.empty(len(t)); mc = np.empty(len(t)); cc = np.empty(len(t), complex)
    cen = w0
    for i in range(len(t)):
        a2 = np.abs(c[i]) ** 2
        for _ in range(40):
            k = np.clip(1 - ((w - cen) / win) ** 2, 0, None) ** 2 * a2
            new = (k * w).sum() / k.sum()
            if abs(new - cen) < 1e-7: break
            cen = new
        wc[i] = cen
        cc[i] = CubicSpline(w, c[i])(cen); u[i] = m * cc[i] + 1j * CubicSpline(w, pc[i])(cen) / g
        cm[i] = abs(cc[i]); mc[i] = CubicSpline(w, mf[i])(cen)
    return dict(t=t, wc=wc, theta=-np.unwrap(np.angle(u)), theta_s=-np.unwrap(np.angle(cc)), amp=cm, mean=mc, sp=sp, v0=v)
def slope(x, y, s):
    c = np.polyfit(x[s], y[s], 1); return c[0], np.std(y[s] - np.polyval(c, x[s]))
