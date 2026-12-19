"""R421 X5-D (added mid-lane, 2026-12-15): the background dependence of the drift law.

The exact lattice identity with a uniform background X = rho and matter perturbation delta is
    d^2<q>/dt^2 = -<q M F(q)> = -rho <delta M delta> - <delta M delta^2>/2
and for a normal mode of frequency omega^2 = rho^2 Mhat + Ghat this is -chi e/rho with
chi = rho^2 Mhat/omega^2, i.e. exactly the coordinator's  box(rho) = T_m/rho.
Consequences measured here, with the SOURCE HELD FIXED IN ABSOLUTE TERMS rather than scaled
with the background:
  (a) fixed action (fixed quantum number N = E/omega, so e ~ rho):  d2<q>/dt2 independent of rho0
  (b) fixed energy density e:                                        d2<q>/dt2 ~ 1/rho0
  collapse time from rho0:  (a) ~ rho0^(1/2),  (b) ~ rho0^1.
python3 rho0.py > rho0.txt
"""
import numpy as np
import lat as LT

L, h, dt, T = 1000, 1.0, 0.05, 200.
lt = LT.Lat(L, h)
BANDS = (0, 1, 2, 3, 4)


def run(rho0, mode_, val):
    rng = np.random.default_rng(421)
    pats = []
    for b in BANDS:
        w2, md = lt.charge_mode(0.0, 1, which=b)
        # at background rho the qb=0 modes keep their pattern and omega = rho*sqrt(Mhat)
        pats.append((lt.place(0.0, md, 1.0, phase=rng.uniform(0, 2 * np.pi)),
                     rho0 * np.sqrt(w2)))
    if mode_ == 'e':          # fixed energy density
        a = np.sqrt(2 * val / sum(w * w for _, w in pats))
    else:                      # fixed action: E = N*omega with N fixed  => e = N*sum(omega)
        e = val * sum(w for _, w in pats)
        a = np.sqrt(2 * e / sum(w * w for _, w in pats))
    q = np.full((L, 5), rho0 - 1.)
    for f, w in pats:
        q = q + a * f
    p = np.zeros_like(q)
    nst = int(round(T / dt))
    r = LT.evolve(lt, q, p, dt, nst, sample=max(1, nst // 2000))
    t = r['t']
    A = np.vstack([np.ones_like(t), t, t * t]).T
    c = np.linalg.lstsq(A, r['mq'], rcond=None)[0]
    # energy density of the matter only (subtract nothing: the uniform background has zero energy)
    e_meas = lt.energy(q, p)
    sig = r['sigma'].mean()
    return dict(rho0=rho0, e=e_meas, d2=2 * c[2], sigma=sig, chi=sig / e_meas,
                amp=a, pred=-e_meas / rho0)


print("flat direction at a general background (uniform q = rho0-1 must stay an exact equilibrium)")
for rho0 in (0.5, 0.7, 1.0, 1.5, 2.0):
    q = np.full((L, 5), rho0 - 1.)
    print(f"   rho0={rho0}: energy {lt.energy(q, np.zeros_like(q)):.3e}"
          f"  max|force| {np.abs(lt.force(q)).max():.3e}")

for mode_, val, lab in (('N', 1e-6, 'FIXED ACTION  N=1e-6 per mode'),
                        ('e', 1e-6, 'FIXED ENERGY DENSITY e=1e-6')):
    print(f"\n== {lab} ==")
    print("   rho0    e_meas       sigma        chi      d2<q>/dt2    -e/rho0     ratio"
          "    t_collapse  rho0/t^2")
    out = []
    for rho0 in (0.5, 0.7, 1.0, 1.5, 2.0):
        d = run(rho0, mode_, val)
        tc = np.sqrt(2 * rho0 / abs(d['d2'])) if d['d2'] else float('nan')
        out.append((rho0, d['d2'], tc))
        print(f"   {rho0:<6} {d['e']:.5e} {d['sigma']:.5e} {d['chi']:.6f} "
              f"{d['d2']:+.5e} {d['pred']:+.5e} {d['d2']/d['pred']:8.5f} {tc:10.2f}")
    r = np.array([o[0] for o in out]); y = np.array([abs(o[1]) for o in out])
    print(f"   inferred exponent d(log|d2<q>/dt2|)/d(log rho0) = "
          f"{np.polyfit(np.log(r), np.log(y), 1)[0]:+.4f}   (predicted "
          f"{0.0 if mode_=='N' else -1.0:+.1f})")
    tc = np.array([o[2] for o in out])
    print(f"   inferred exponent d(log t_collapse)/d(log rho0) = "
          f"{np.polyfit(np.log(r), np.log(tc), 1)[0]:+.4f}   (predicted "
          f"{0.5 if mode_=='N' else 1.0:+.1f})")
