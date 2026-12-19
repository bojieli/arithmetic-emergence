"""R421 validation of the 1D reduction and the solver. Run before any production number."""
import numpy as np, scipy.sparse as sp
import lat as LT

print("=" * 78)
print("V0  1D reduction against the full 3D lattice operators of round413/h2_dilaton.py")
# --- verbatim construction from round413/structure/h2_dilaton.py (C8 section) ---
n = 5
L = 10
g4 = np.indices((L, L, L, n)).reshape(4, -1)
NL = g4.shape[1]
def lidx(a, s):
    c = g4.copy(); c[a] += s
    if a == 1: c[3] += g4[0] * s
    return np.ravel_multi_index((c[0] % L, c[1] % L, c[2] % L, c[3] % n), (L, L, L, n))
I = sp.identity(NL, format='csr'); rows = np.arange(NL)
def Pm(p): return sp.csr_matrix((np.ones(NL), (rows, p)), shape=(NL, NL))
Mh = sp.csr_matrix((NL, NL)); Gh = sp.csr_matrix((NL, NL))
wts = np.array([73920, 13860, -9240, -2464, 2016, 264, -231]); lens = np.array([1, 4, 6, 9, 11, 14, 16])
for a in range(3):
    for s in (1, -1):
        for l, wt in zip(lens, wts): Mh = Mh + wt / 625000 * (I - Pm(lidx(a, s * l)))
        Gh = Gh + (16 * (I - Pm(lidx(a, 5 * s))) - (I - Pm(lidx(a, 10 * s)))) / 300
# --- y,z-uniform random field ---
rng = np.random.default_rng(421)
prof = rng.normal(size=(L, 5))
f3 = np.broadcast_to(prof[:, None, None, :], (L, L, L, 5)).reshape(-1).copy()
m3 = (Mh @ f3).reshape(L, L, L, 5)
g3 = (Gh @ f3).reshape(L, L, L, 5)
print("   y,z-uniformity of M f, G f (max deviation from the y=z=0 slice):",
      np.abs(m3 - m3[:, :1, :1, :]).max(), np.abs(g3 - g3[:, :1, :1, :]).max())
lt = LT.Lat(L, 1.0)
print("   max |M_3D - M_1D| =", np.abs(m3[:, 0, 0, :] - lt.M(prof)).max(),
      "  max |G_3D - G_1D| =", np.abs(g3[:, 0, 0, :] - lt.G(prof)).max())

print("=" * 78)
print("V1  flat direction exact at every spacing (uniform q = S)")
for h in (1.0, 0.5, 0.25):
    for S in (-0.5, 0.0, 0.7, 3.0):
        lt = LT.Lat(100, h)
        q = np.full((100, 5), S)
        print(f"   h={h} S={S:+.1f}: energy {lt.energy(q, np.zeros_like(q)):.3e}"
              f"  max|force| {np.abs(lt.force(q)).max():.3e}  sigma {lt.sigma(q):.3e}")

print("=" * 78)
print("V2  neutral-branch dispersion: measured omega^2 vs Gsym(kap)/h^2 + Msym(kap)")
for h, Lb, nmode in ((1.0, 1000, 32), (1.0, 1000, 8), (0.5, 1000, 16), (0.25, 500, 4)):
    lt = LT.Lat(Lb, h); kap = 2 * np.pi * nmode / Lb
    pred = LT.gsym(kap) / h**2 + LT.msym(kap)
    om = np.sqrt(pred); T = 2 * np.pi / om
    dt = T / 400
    q = 1e-6 * np.cos(kap * np.arange(Lb))[:, None] * np.ones(5)
    p = np.zeros_like(q)
    r = LT.evolve(lt, q.copy(), p, dt, int(round(4 * T / dt)), sample=1, kproj=kap)
    a = r['proj'][:, 0]
    # frequency from the ratio of the 2nd derivative to the amplitude (exact for a pure mode)
    d2 = (a[2:] - 2 * a[1:-1] + a[:-2]) / dt**2
    # for velocity Verlet with a linear force, q_{n+1}-2q_n+q_{n-1} = -dt^2 omega^2 q_n exactly,
    # so this estimator carries no time-step bias at all.
    om2 = -np.mean(d2 / a[1:-1])
    print(f"   h={h} L={Lb} kap={kap:.6f}: predicted {pred:.12e}  measured {om2:.12e}"
          f"  rel {om2/pred-1:+.3e}")

print("=" * 78)
print("V3  exact identity  d^2<q>/dt^2 = -sigma  (free background, random data)")
lt = LT.Lat(100, 1.0)
q = 0.01 * rng.normal(size=(100, 5)); p = 0.01 * rng.normal(size=(100, 5))
dt = 0.02
r = LT.evolve(lt, q.copy(), p.copy(), dt, 400, sample=1)
d2 = (r['mq'][2:] - 2 * r['mq'][1:-1] + r['mq'][:-2]) / dt**2
print("   max |d2<q>/dt2 + sigma| / max|sigma| =",
      np.abs(d2 + r['sigma'][1:-1]).max() / np.abs(r['sigma']).max())
print("   energy drift rel:", r['E'][-1] / r['E0'] - 1)

print("=" * 78)
print("V4  Bloch blocks against dense Hessian (L=50, h=1)")
lt = LT.Lat(50, 1.0)
A = lt.hess_dense()
print("   Hessian symmetric to", np.abs(A - A.T).max(), " zero modes:", (np.linalg.eigvalsh(A) < 1e-12).sum())
ev = np.sort(np.linalg.eigvalsh(A))
bl = []
for m in range(10):
    qb = 2 * np.pi * m / 50
    bl += list(np.linalg.eigvalsh(lt.bloch_block(qb)))
bl = np.sort(np.array(bl))
print("   max |dense - Bloch| over all 250 eigenvalues:", np.abs(ev - bl).max())
print("   lowest 6 eigenvalues:", np.round(ev[:6], 12))

print("=" * 78)
print("V5  charged rest frequencies at Bloch momentum 0 (G acts trivially on period-5 states)")
lt = LT.Lat(100, 1.0)
B = lt.bloch_block(0.0)
w, v = np.linalg.eigh(B)
print("   eigenvalues at qb=0:", np.round(w[:12], 10))
print("   m2^2 = (5-sqrt5)/16 =", (5 - np.sqrt(5)) / 16, " m2 =", np.sqrt((5 - np.sqrt(5)) / 16))
print("   sin^2(pi/5)/2 =", np.sin(np.pi / 5)**2 / 2)
for j in range(12):
    mode = v[:, j].reshape(5, 5)
    ch = [abs(np.einsum('ac,c->a', mode, np.exp(-2j*np.pi*nn*np.arange(5)/5)/np.sqrt(5)))**2
          for nn in range(5)]
    ch = np.array([c.sum() for c in ch])
    f = lt.place(0.0, mode, 1.0)
    num = np.mean(f * lt.M(f)); den = np.mean(f * lt.hess_mv(f))
    print(f"   mode {j}: omega2={w[j]:.10f} omega={np.sqrt(max(w[j],0)):.8f} charge weights="
          f"{np.round(ch,4)}  chi={num/den:.12f}")

print("=" * 78)
print("V6  time-step convergence of the energy (bath-like data)")
lt = LT.Lat(100, 1.0)
q0 = 0.02 * rng.normal(size=(100, 5)); p0 = 0.02 * rng.normal(size=(100, 5))
for dt in (0.08, 0.04, 0.02):
    r = LT.evolve(lt, q0.copy(), p0.copy(), dt, int(round(40 / dt)), sample=10)
    print(f"   dt={dt}: |dE/E| = {abs(r['E'][-1]/r['E0']-1):.3e}")
