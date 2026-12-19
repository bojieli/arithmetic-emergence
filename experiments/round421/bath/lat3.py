"""R421 full 3D microscopic lattice (L^3 x 5), to check that the plane-symmetric results of
lat.py are not special to that sector.  Same operators as round413/structure/h2_dilaton.py.
   python3 lat3.py validate
   python3 lat3.py run <name> <L> <kind> <eb> <T> [dt]
"""
import sys, json
import numpy as np

CW = np.array([73920., 13860., -9240., -2464., 2016., 264., -231.])
DL = np.array([1, 4, 6, 9, 11, 14, 16])
W = CW / (5**7 * 8)


class Lat3:
    def __init__(self, L, h=1.0):
        assert L % 5 == 0
        self.L, self.h = L, h
        x = np.arange(L)[:, None]
        c = np.arange(5)[None, :]
        # x-dependent counter permutations; only d mod 5 = +-1 occurs
        self.icp = ((c + x) % 5)[:, None, None, :] * np.ones((1, L, L, 1), int)
        self.icm = ((c - x) % 5)[:, None, None, :] * np.ones((1, L, L, 1), int)

    def _ctw(self, f, sign):
        idx = self.icp if sign > 0 else self.icm
        return np.take_along_axis(f, idx, axis=3)

    def M(self, f):
        out = np.zeros_like(f)
        for w, d in zip(W, DL):
            for s in (1, -1):
                # x and z axes: plain shifts (no twist)
                out += w * (f - np.roll(f, -s * d, 0))
                out += w * (f - np.roll(f, -s * d, 2))
                # y axis: shift y by s*d and the counter by x*s*d = x*(s*(d mod +-1))
                sg = s * (1 if d % 5 == 1 else -1)
                out += w * (f - self._ctw(np.roll(f, -s * d, 1), sg))
        return out

    def G(self, f):
        out = np.zeros_like(f)
        for a in (0, 1, 2):
            for s in (1, -1):
                if a == 1:   # y shifts by multiples of 5 leave the counter alone (5x = 0 mod 5)
                    out += (16 * (f - np.roll(f, -5 * s, 1)) - (f - np.roll(f, -10 * s, 1))) / 300.
                else:
                    out += (16 * (f - np.roll(f, -5 * s, a)) - (f - np.roll(f, -10 * s, a))) / 300.
        return out / self.h**2

    def force(self, q):
        F = q + 0.5 * q * q
        return -(1. + q) * self.M(F) - self.G(q)

    def energy(self, q, p):
        F = q + 0.5 * q * q
        return (np.mean(p * p) + np.mean(F * self.M(F)) + np.mean(q * self.G(q))) / 2.

    def sigma(self, q):
        return np.mean(q * self.M(q + 0.5 * q * q))

    def chi(self, q):
        return np.mean(q * self.M(q)) / np.mean(q * (self.M(q) + self.G(q)))


def validate():
    import scipy.sparse as sp
    n, L = 5, 10
    g4 = np.indices((L, L, L, n)).reshape(4, -1); NL = g4.shape[1]
    def lidx(a, s):
        c = g4.copy(); c[a] += s
        if a == 1: c[3] += g4[0] * s
        return np.ravel_multi_index((c[0] % L, c[1] % L, c[2] % L, c[3] % n), (L, L, L, n))
    I = sp.identity(NL, format='csr'); rows = np.arange(NL)
    def Pm(p): return sp.csr_matrix((np.ones(NL), (rows, p)), shape=(NL, NL))
    Mh = sp.csr_matrix((NL, NL)); Gh = sp.csr_matrix((NL, NL))
    wts = [73920, 13860, -9240, -2464, 2016, 264, -231]; lens = [1, 4, 6, 9, 11, 14, 16]
    for a in range(3):
        for s in (1, -1):
            for l, wt in zip(lens, wts): Mh = Mh + wt / 625000 * (I - Pm(lidx(a, s * l)))
            Gh = Gh + (16 * (I - Pm(lidx(a, 5 * s))) - (I - Pm(lidx(a, 10 * s)))) / 300
    rng = np.random.default_rng(421)
    f = rng.normal(size=(L, L, L, 5))
    lt = Lat3(L, 1.0)
    print("max|M_sparse - M_lat3| =", np.abs((Mh @ f.ravel()).reshape(f.shape) - lt.M(f)).max())
    print("max|G_sparse - G_lat3| =", np.abs((Gh @ f.ravel()).reshape(f.shape) - lt.G(f)).max())
    for S in (-0.5, 0.0, 0.7, 3.0):
        q = np.full_like(f, S)
        print(f"   flat direction S={S}: energy {lt.energy(q, np.zeros_like(q)):.2e}"
              f" max|force| {np.abs(lt.force(q)).max():.2e}")


def bath(lt, kind, eb, rng):
    L = lt.L
    q = np.zeros((L, L, L, 5))
    if kind == 'cold':
        # charged modes at zero Bloch momentum in all three directions: period 5 in x,
        # built from the 1D construction, uniform in y and z (then randomized in y,z phase)
        import lat as LT
        l1 = LT.Lat(L, lt.h)
        for b in range(5):
            w2, mode = l1.charge_mode(0.0, 1, which=b)
            f1 = l1.place(0.0, mode, 1.0, phase=rng.uniform(0, 2 * np.pi))
            q += f1[:, None, None, :] * np.ones((1, L, L, 1))
    elif kind == 'cold3':
        # same, but with an independent realization per (y,z) column: a genuinely 3D bath
        import lat as LT
        l1 = LT.Lat(L, lt.h)
        for b in range(5):
            w2, mode = l1.charge_mode(0.0, 1, which=b)
            for _ in range(1):
                ph = rng.uniform(0, 2 * np.pi, size=(1, L, L, 1))
                f1 = l1.place(0.0, mode, 1.0, phase=0.0)
                g1 = l1.place(0.0, mode, 1.0, phase=np.pi / 2)
                q += (f1[:, None, None, :] * np.cos(ph) + g1[:, None, None, :] * np.sin(ph))
    elif kind.startswith('rad'):
        nmode = int(kind[3:])
        kap = 2 * np.pi * nmode / L
        x = np.arange(L)
        for ax in (0, 1, 2):
            sh = [1, 1, 1, 1]; sh[ax] = L
            ph = rng.uniform(0, 2 * np.pi)
            q += np.cos(kap * x + ph).reshape(sh)
    else:
        raise ValueError(kind)
    e = (np.mean(q * lt.M(q)) + np.mean(q * lt.G(q))) / 2.
    q *= np.sqrt(eb / e)
    return q


if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        validate(); sys.exit()
    _, _, name, L, kind, eb, T = sys.argv[:7]
    dt = float(sys.argv[7]) if len(sys.argv) > 7 else 0.05
    L, eb, T = int(L), float(eb), float(T)
    lt = Lat3(L, 1.0)
    rng = np.random.default_rng(421)
    q = bath(lt, kind, eb, rng)
    p = np.zeros_like(q)
    chi0 = lt.chi(q); e0 = lt.energy(q, p)
    nst = int(round(T / dt)); samp = max(1, nst // 400)
    a = lt.force(q)
    ts, mq, sg = [], [], []
    for i in range(nst + 1):
        if i % samp == 0:
            ts.append(i * dt); mq.append(float(q.mean())); sg.append(float(lt.sigma(q)))
        if i == nst: break
        p += 0.5 * dt * a; q += dt * p
        a = lt.force(q)
        p += 0.5 * dt * a
    ts = np.array(ts); mq = np.array(mq); sg = np.array(sg)
    A = np.vstack([np.ones_like(ts), ts, ts * ts]).T
    c = np.linalg.lstsq(A, mq, rcond=None)[0]
    out = dict(name=name, L=L, kind=kind, eb=eb, T=T, dt=dt, chi_pred=float(chi0),
               e=float(e0), chi_meas=float(np.mean(sg) / e0), drift_d2=float(2 * c[2]),
               E_end=float(lt.energy(q, p) / e0 - 1))
    json.dump(out, open(f'res3/{name}.json', 'w'), indent=1)
    print(name, json.dumps(out), flush=True)
