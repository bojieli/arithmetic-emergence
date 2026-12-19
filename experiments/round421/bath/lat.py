"""R421 round421/bath: 1D (plane-symmetric) reduction of the canonical R372 lattice.

Field q[x,c], x in Z_L (the twisted spatial axis), c in Z_5 (counter residue).
The configuration is uniform in the other two spatial axes (y,z); that sector is
exactly invariant, see the reduction note in protocol.md.

Operators (identical construction to round413/structure/h2_dilaton.py, restricted):
  M_lat = M_x + M_y ,  M_x f = sum_l W_l (2f - T_x^{+l} f - T_x^{-l} f),  W_l = C_l/(5^7 * 8)
                       M_y f[x,c] = (2 f[x,c] - f[x,c+x] - f[x,c-x])/8     (the twist; z-part is 0)
  G_lat f = [16(2f - T_x^{5}f - T_x^{-5}f) - (2f - T_x^{10}f - T_x^{-10}f)]/300
  G_h = G_lat / h^2   (the gradient carries 1/h^2 under refinement; M carries none -- R415 1.5)
  H = <p^2/2> + (<F M F> + <q G_h q>)/2,  F(q) = q + q^2/2,  X = 1 + q
  q_tt = -(1+q) M F(q) - G_h q
Exact identity in a periodic box (M and G annihilate constants and are symmetric):
  d^2<q>/dt^2 = -<q M F(q)> =: -sigma        (sigma = the gravitational charge density)
"""
import numpy as np

CW = np.array([73920., 13860., -9240., -2464., 2016., 264., -231.])
DL = np.array([1, 4, 6, 9, 11, 14, 16])
W = CW / (5**7 * 8)


def msym(kap):
    """symbol of M_x on the counter-uniform (neutral) branch, one axis, lattice momentum kap."""
    return sum(w * (2 - 2 * np.cos(kap * d)) for w, d in zip(W, DL))


def gsym(kap):
    """symbol of G_lat (without 1/h^2)."""
    return (16 * (2 - 2 * np.cos(5 * kap)) - (2 - 2 * np.cos(10 * kap))) / 300.


class Lat:
    def __init__(self, L, h=1.0):
        assert L % 5 == 0
        self.L, self.h = L, h
        x = np.arange(L)[:, None]
        c = np.arange(5)[None, :]
        self.ip = (c + x) % 5           # T_c^{+x}
        self.im = (c - x) % 5           # T_c^{-x}
        self.rows = np.arange(L)[:, None] * np.ones(5, int)

    def My(self, f):
        return (2 * f - f[self.rows, self.ip] - f[self.rows, self.im]) / 8.

    def Mx(self, f):
        out = np.zeros_like(f)
        for w, d in zip(W, DL):
            out += w * (2 * f - np.roll(f, d, 0) - np.roll(f, -d, 0))
        return out

    def M(self, f):
        return self.Mx(f) + self.My(f)

    def G(self, f):
        g = (16 * (2 * f - np.roll(f, 5, 0) - np.roll(f, -5, 0))
             - (2 * f - np.roll(f, 10, 0) - np.roll(f, -10, 0))) / 300.
        return g / self.h**2

    def force(self, q):
        F = q + 0.5 * q * q
        return -(1. + q) * self.M(F) - self.G(q)

    def energy(self, q, p):
        F = q + 0.5 * q * q
        return (np.mean(p * p) + np.mean(F * self.M(F)) + np.mean(q * self.G(q))) / 2.

    def parts(self, q, p):
        """(kinetic, M-potential, G-potential) densities."""
        F = q + 0.5 * q * q
        return (np.mean(p * p) / 2., np.mean(F * self.M(F)) / 2., np.mean(q * self.G(q)) / 2.)

    def sigma(self, q):
        """gravitational charge density = <q M F(q)>;  d^2<q>/dt^2 = -sigma."""
        return np.mean(q * self.M(q + 0.5 * q * q))

    # ---- Hessian at X = 1 (quadratic operator  M + G_h) --------------------
    def hess_mv(self, f):
        return self.M(f) + self.G(f)

    def hess_dense(self):
        n = self.L * 5
        A = np.zeros((n, n))
        e = np.zeros((self.L, 5))
        for i in range(n):
            e.flat[i] = 1.
            A[:, i] = self.hess_mv(e).ravel()
            e.flat[i] = 0.
        return A

    def bloch_block(self, qb):
        """Hessian block at Bloch momentum qb (magnetic cell = 5 sites x 5 counter).
        Basis index (a,c): site x = 5n+a.  Returns a 25x25 Hermitian matrix."""
        B = np.zeros((25, 25), complex)
        for a in range(5):
            for c in range(5):
                i = 5 * a + c
                # M_y at site x = 5n+a: counter shift by a (x mod 5)
                B[i, i] += 2 / 8.
                B[i, 5 * a + (c + a) % 5] -= 1 / 8.
                B[i, 5 * a + (c - a) % 5] -= 1 / 8.
                # M_x
                for w, d in zip(W, DL):
                    B[i, i] += 2 * w
                    for s in (+1, -1):
                        a2 = (a + s * d) % 5
                        B[i, 5 * a2 + c] -= w * np.exp(1j * qb * (a + s * d - a2))
                # G
                for mul, pref in ((5, 16.), (10, -1.)):
                    B[i, i] += pref * 2 / 300. / self.h**2
                    for s in (+1, -1):
                        a2 = (a + s * mul) % 5
                        B[i, 5 * a2 + c] -= pref * np.exp(1j * qb * (a + s * mul - a2)) / 300. / self.h**2
        return (B + B.conj().T) / 2.

    def bloch_charge_block(self, qb, n):
        """Hessian block at Bloch momentum qb in counter-charge sector n: 5x5 over sublattice
        a = x mod 5.  The counter charge is exactly conserved (M_y is diagonal in counter
        Fourier, M_x and G are counter-independent), so this is an exact block decomposition."""
        B = np.zeros((5, 5), complex)
        for a in range(5):
            B[a, a] += np.sin(np.pi * n * a / 5)**2 / 2.          # M_y
            for w, d in zip(W, DL):                                # M_x
                B[a, a] += 2 * w
                for s in (+1, -1):
                    a2 = (a + s * d) % 5
                    B[a, a2] -= w * np.exp(1j * qb * (a + s * d - a2))
            for mul, pref in ((5, 16.), (10, -1.)):                # G
                B[a, a] += pref * 2 / 300. / self.h**2
                for s in (+1, -1):
                    a2 = (a + s * mul) % 5
                    B[a, a2] -= pref * np.exp(1j * qb * (a + s * mul - a2)) / 300. / self.h**2
        return (B + B.conj().T) / 2.

    def charge_mode(self, qb, n, which=0):
        """(omega^2, 5x5 complex (a,c) pattern) for band `which` of charge sector n."""
        w, v = np.linalg.eigh(self.bloch_charge_block(qb, n))
        psi = v[:, which]
        mode = psi[:, None] * np.exp(2j * np.pi * n * np.arange(5) / 5)[None, :]
        return w[which], mode

    def bloch_mode(self, qb, which=0, charge=None):
        """eigenvector of the Bloch block; returns (omega2, mode as (5,5) complex (a,c))."""
        B = self.bloch_block(qb)
        w, v = np.linalg.eigh(B)
        if charge is None:
            idx = np.argsort(w)[which]
            return w[idx], v[:, idx].reshape(5, 5)
        # weight in counter-charge +-n (n and -n are a degenerate conjugate pair)
        cand = []
        for j in range(25):
            psi = v[:, j].reshape(5, 5)
            wt = 0.
            for nn in (charge % 5, (-charge) % 5):
                a = np.einsum('ac,c->a', psi, np.exp(-2j * np.pi * nn * np.arange(5) / 5)) / np.sqrt(5)
                wt += float(np.sum(np.abs(a)**2))
            if wt > 0.99:
                cand.append(j)
        cand.sort(key=lambda j: w[j])
        j = cand[which]
        return w[j], v[:, j].reshape(5, 5)

    def place(self, qb, mode, amp, phase=0.0):
        """real standing-wave realization of a Bloch mode at momentum qb, unit rms per component."""
        # the Bloch blocks are built in the cell-index gauge, f(x=5n+a) = psi_a exp(i qb 5n)
        nn = np.arange(self.L) // 5
        a = np.arange(self.L) % 5
        f = mode[a, :] * np.exp(1j * qb * 5 * nn)[:, None]
        f = np.real(f * np.exp(1j * phase))
        f /= np.sqrt(np.mean(f * f))
        return amp * f


def evolve(lat, q, p, dt, nsteps, sample=1, pin=False, kproj=None, src=None):
    """velocity Verlet. `src` is a constant external acceleration (a static source).
    Returns dict of time series."""
    def acc(q):
        a = lat.force(q)
        if src is not None:
            a = a + src
        if pin:
            a = a - a.mean()
        return a
    a = acc(q)
    ts, mq, sg, en, pr = [], [], [], [], []
    e0 = lat.energy(q, p)
    kx = None
    if kproj is not None:
        kx = np.cos(kproj * np.arange(lat.L))[:, None] * np.ones(5)
        kx /= np.sum(kx * kx)
        kxs = np.sin(kproj * np.arange(lat.L))[:, None] * np.ones(5)
        kxs /= np.sum(kxs * kxs)
    for i in range(nsteps + 1):
        if i % sample == 0:
            ts.append(i * dt)
            mq.append(q.mean())
            sg.append(lat.sigma(q))
            en.append(lat.energy(q, p))
            if kx is not None:
                pr.append((np.sum(q * kx), np.sum(q * kxs),
                           np.sum(p * kx), np.sum(p * kxs)))
        if i == nsteps:
            break
        p += 0.5 * dt * a
        q += dt * p
        a = acc(q)
        p += 0.5 * dt * a
    out = dict(t=np.array(ts), mq=np.array(mq), sigma=np.array(sg), E=np.array(en), E0=e0)
    if kx is not None:
        out['proj'] = np.array(pr)
    return out
