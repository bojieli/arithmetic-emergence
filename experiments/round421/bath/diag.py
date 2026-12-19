"""R421 diagnostic: what happens to a long-wave neutral perturbation on top of a bath?
Growth rate vs wavenumber, bath energy, bath coherence. python3 diag.py > diag.txt"""
import numpy as np
import lat as LT

L = 1000
NS = [4, 8, 16, 32, 64, 200]


def bath_cold(lt, eb, rng, bands=(0, 1, 2, 3, 4)):
    pats = []
    for b in bands:
        w2, mode = lt.charge_mode(0.0, 1, which=b)
        pats.append((lt.place(0.0, mode, 1.0, phase=rng.uniform(0, 2 * np.pi)), np.sqrt(w2)))
    a = np.sqrt(2 * eb / sum(w * w for _, w in pats))
    q = np.zeros((lt.L, 5))
    for f, w in pats:
        q += a * f
    return q


def track(lt, q0, eps, T, dt, pin=True, seed_ns=NS):
    L = lt.L
    x = np.arange(L)
    cos = {n: np.cos(2 * np.pi * n * x / L)[:, None] * np.ones(5) for n in seed_ns}
    q = q0.copy()
    for n in seed_ns:                      # seed every wavenumber at once (all linear)
        q = q + eps * cos[n]
    p = np.zeros_like(q)
    nst = int(round(T / dt))
    samp = max(1, nst // 500)
    nrm = {n: np.sum(cos[n] * cos[n]) for n in seed_ns}
    ts, am = [], []
    a = lt.force(q)
    if pin:
        a -= a.mean()
    for i in range(nst + 1):
        if i % samp == 0:
            ts.append(i * dt)
            am.append([np.sum(q * cos[n]) / nrm[n] for n in seed_ns])
        if i == nst:
            break
        p += 0.5 * dt * a; q += dt * p
        a = lt.force(q)
        if pin:
            a -= a.mean()
        p += 0.5 * dt * a
    return np.array(ts), np.array(am)


def rate(ts, a):
    """growth rate of the envelope from the log of the running max of |a|."""
    env = np.maximum.accumulate(np.abs(a))
    m = env > 0
    if m.sum() < 10:
        return 0.0
    c = np.polyfit(ts[m][len(ts) // 4:], np.log(env[m][len(ts) // 4:]), 1)
    return c[0]


print("growth rate lambda(k) of a seeded long-wave neutral perturbation, cold bath, pinned")
print("   (seed amplitude 1e-10; a pure oscillation gives lambda ~ 0)")
for eb in (1e-6, 1e-5, 1e-4):
    for bands in ((0, 1, 2, 3, 4), (0,)):
        lt = LT.Lat(L, 1.0)
        rng = np.random.default_rng(421)
        q0 = bath_cold(lt, eb, rng, bands)
        ts, am = track(lt, q0, 1e-10, 1500., 0.05)
        rs = [rate(ts, am[:, j]) for j in range(len(NS))]
        gro = [am[:, j].max() / 1e-10 for j in range(len(NS))]
        print(f"  e_bath={eb:<8} bands={len(bands)} rms_q={np.sqrt(np.mean(q0*q0)):.4f}")
        print("     n      :", "  ".join(f"{n:>9d}" for n in NS))
        print("     lambda :", "  ".join(f"{r:9.5f}" for r in rs))
        print("     growth :", "  ".join(f"{g:9.2e}" for g in gro))
        print("     sqrt(e_bath) =", np.sqrt(eb), " omega_bath = 0.359436")
print()
print("control: no bath at all (pure vacuum)")
lt = LT.Lat(L, 1.0)
ts, am = track(lt, np.zeros((L, 5)), 1e-10, 1500., 0.05)
print("     lambda :", "  ".join(f"{rate(ts, am[:, j]):9.5f}" for j in range(len(NS))))
print("     growth :", "  ".join(f"{am[:, j].max()/1e-10:9.2e}" for j in range(len(NS))))
