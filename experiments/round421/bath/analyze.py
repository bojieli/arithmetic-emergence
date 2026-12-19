"""R421 analysis of res/*.json -> the tables in report.md.  python3 analyze.py > analyze.txt"""
import json, glob, os
import numpy as np
import lat as LT
from cfg import configs

C = configs()
R = {}
for fn in sorted(glob.glob('res/*.json')):
    d = json.load(open(fn))
    R[d['name']] = d


def g(n, k, default=float('nan')):
    return R[n].get(k, default) if n in R else default


print("=" * 100)
print("X3 TABLE 1. chi = sigma_bar/e for massless-branch radiation: the lattice figure 23.1 k^6 h^8")
print("   name                  kappa       h     chi_predicted   chi_measured    meas/pred-1   dE/E")
rad = []
for nm in sorted(R):
    if not nm.startswith('c_rad'):
        continue
    c = C[nm]
    kinds = c['bath'] if isinstance(c['bath'], list) else [c['bath']]
    n = abs(kinds[0][1][0])
    kap = 2 * np.pi * n / c['L']
    print(f"   {nm:<22}{kap:.7f} {c['h']:<6} {g(nm,'chi_pred'):.9e} {g(nm,'chi_meas'):.9e}"
          f"  {g(nm,'chi_meas')/g(nm,'chi_pred')-1:+.3e}  {g(nm,'E_drift'):+.1e}")
    rad.append((nm, kap, c['h'], g(nm, 'chi_pred'), g(nm, 'chi_meas')))

print("\n   the two power laws (measured ratios against the exact pre-registered ratios):")


def find(kap, h):
    for nm, k2, h2, cp, cm in rad:
        if abs(k2 - kap) < 1e-9 and abs(h2 - h) < 1e-12 and nm.count('_') == 3:
            return nm, cp, cm
    return None, None, None


K = {n: 2 * np.pi * n / 1000 for n in (4, 8, 16, 32)}
for (n1, h1, n2, h2, law) in ((4, 1.0, 8, 1.0, 'double k at fixed h'),
                              (8, 1.0, 16, 1.0, 'double k at fixed h'),
                              (16, 1.0, 32, 1.0, 'double k at fixed h'),
                              (8, 1.0, 4, 0.5, 'halve h at fixed physical k'),
                              (16, 1.0, 8, 0.5, 'halve h at fixed physical k'),
                              (16, 0.5, 8, 0.25, 'halve h at fixed physical k')):
    a, cp1, cm1 = find(K[n1], h1)
    b, cp2, cm2 = find(K[n2], h2)
    if a and b:
        print(f"   {law:<28} ({K[n1]:.6f},{h1}) -> ({K[n2]:.6f},{h2}):"
              f" predicted {cp2/cp1:12.6f}  measured {cm2/cm1:12.6f}"
              f"  ratio {(cm2/cm1)/(cp2/cp1):.5f}")

print("\n   controls")
for nm in ('c_rad_n8_h1.0_amp', 'c_rad_n8_h1.0_dt2', 'c_rad_n8_h1.0_L2000', 'c_rad_alone'):
    if nm in R:
        print(f"   {nm:<24} chi_pred {g(nm,'chi_pred'):.9e}  chi_meas {g(nm,'chi_meas'):.9e}"
              f"  rel {g(nm,'chi_meas')/g(nm,'chi_pred')-1:+.3e}")

print("=" * 100)
print("X3 TABLE 2. chi for the massive |charge|=1 band: does kinetic energy gravitate?")
print("   (GR would give 1.000000 for every row; chi = M/omega^2 = 1 - gradient fraction = 1/gamma^2)")
print("   qb*5/pi    h      chi_predicted   chi_measured    meas/pred-1    dE/E")
for h in (1.0, 0.5, 0.25):
    for j in (0, 25, 50, 75, 100):
        nm = f'c_chg_j{j}_h{h}'
        if nm in R:
            print(f"   {j/100:<10} {h:<6} {g(nm,'chi_pred'):.9f} {g(nm,'chi_meas'):.9f}"
                  f"  {g(nm,'chi_meas')/g(nm,'chi_pred')-1:+.3e}  {g(nm,'E_drift'):+.1e}")
print("   controls")
for nm in ('c_chg_j0_h1.0_amp', 'c_chg_j100_h1.0_amp', 'c_chg_j0_h1.0_dt2',
           'c_chg_j0_h1.0_free', 'c_chg_j100_h1.0_free', 'c_chg_j0_h1.0_L2000'):
    if nm in R:
        print(f"   {nm:<24} chi_pred {g(nm,'chi_pred'):.9f}  chi_meas {g(nm,'chi_meas'):.9f}"
              f"  rel {g(nm,'chi_meas')/g(nm,'chi_pred')-1:+.3e}")

print("=" * 100)
print("X3 TABLE 3. equal-energy comparison (hot box)")
print("   name              e_measured    chi_pred      chi_meas     drift d2<q>/dt2   -chi*e")
for nm in ('c_pack', 'c_pack_half', 'c_pack_rad', 'c_pack_hot', 'c_rad_alone'):
    if nm in R:
        print(f"   {nm:<18}{g(nm,'e_measured'):.5e}  {g(nm,'chi_pred'):.7f}  "
              f"{g(nm,'chi_meas'):.7f}  {g(nm,'drift_fit_d2'):+.4e}  "
              f"{-g(nm,'chi_meas')*g(nm,'e_measured'):+.4e}")
if 'c_pack_half' in R and 'c_pack_rad' in R:
    dQ = g('c_pack_rad', 'chi_meas') * g('c_pack_rad', 'e_measured') \
        - g('c_pack_half', 'chi_meas') * g('c_pack_half', 'e_measured')
    dE = g('c_pack_rad', 'e_measured') - g('c_pack_half', 'e_measured')
    print(f"   packet+radiation vs packet alone: dQ/dE = {dQ/dE:.6e}"
          f"   (predicted {g('c_rad_alone','chi_pred'):.6e}, GR: 1)")
    dQ = g('c_pack_hot', 'chi_meas') * g('c_pack_hot', 'e_measured') \
        - g('c_pack_half', 'chi_meas') * g('c_pack_half', 'e_measured')
    dE = g('c_pack_hot', 'e_measured') - g('c_pack_half', 'e_measured')
    print(f"   packet+hot matter vs packet alone: dQ/dE = {dQ/dE:.6f}"
          f"   (predicted {g('c_chg_j100_h1.0','chi_pred'):.6f}, GR: 1)")

print("=" * 100)
print("X5 TABLE 4. drift of the mean amplitude (free background)")
print("   name                 e_measured   chi_pred   chi_meas   d2<q>/dt2     -chi*e      ratio"
      "    identity_err")
for nm in sorted(n for n in R if n.startswith('d_')):
    ch = g(nm, 'chi_meas'); e = g(nm, 'e_measured')
    cp = g(nm, 'chi_pred')
    cp = float('nan') if cp is None else cp
    pred = -ch * e if (not np.isnan(ch) and e) else 0.0
    d2 = g(nm, 'drift_fit_d2')
    print(f"   {nm:<21}{e:.4e}  {cp:8.5f}  {ch:8.5f}  {d2:+.4e}"
          f"  {pred:+.4e}  {d2/pred if pred else float('nan'):8.5f}  {g(nm,'identity_err'):.1e}")
print("   volume scaling at fixed TOTAL bath energy (rate must halve per box doubling):")
for a, b in (('d_cold_e1', 'd_cold_e1_L2000'), ('d_cold_e1_L2000', 'd_cold_e1_L4000')):
    if a in R and b in R:
        print(f"   {a} -> {b}: rate ratio {g(b,'drift_fit_d2')/g(a,'drift_fit_d2'):.5f}"
              f"  (predicted 0.5)")
if 'd_cold_e1_L2000_den' in R:
    print(f"   fixed-density control L=2000: rate ratio to L=1000 "
          f"{g('d_cold_e1_L2000_den','drift_fit_d2')/g('d_cold_e1','drift_fit_d2'):.5f}"
          f"  (predicted 1.0)")
print("   bath energy scaling (rate must be linear in the trace):")
for a, b in (('d_cold_e1', 'd_cold_e4'), ('d_cold_e4', 'd_cold_e16')):
    if a in R and b in R:
        print(f"   {a} -> {b}: rate ratio {g(b,'drift_fit_d2')/g(a,'drift_fit_d2'):.5f}"
              f"  (predicted 4.0)")

print("=" * 100)
print("X3 TABLE 3b. chi(t) for the dispersing packet runs (sigma/e in windows of the time series)")
for nm in ('c_pack', 'c_pack_half', 'c_pack_rad', 'c_pack_hot'):
    if not os.path.exists(f'res/{nm}.npz'):
        continue
    z = np.load(f'res/{nm}.npz'); e = g(nm, 'e_measured')
    s = z['sigma']; t = z['t']; nb = 8
    w = len(s) // nb
    print(f"   {nm:<14} chi_pred {g(nm,'chi_pred'):.5f} | " +
          " ".join(f"t<{t[min((i+1)*w,len(t)-1)]:.0f}:{s[i*w:(i+1)*w].mean()/e:.4f}" for i in range(nb)))
