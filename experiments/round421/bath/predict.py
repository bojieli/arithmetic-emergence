"""R421 pre-registration: every number quoted in protocol.md is printed here.
Run BEFORE any production run.  python3 predict.py > predict.txt"""
import numpy as np
from fractions import Fraction as Fr
import lat as LT

print("== exact stencil moments (reproduces round415/review/symbols.py) ==")
Cf = [73920, 13860, -9240, -2464, 2016, 264, -231]; Df = [1, 4, 6, 9, 11, 14, 16]
for m in (0, 2, 4, 6, 8):
    s = sum(Fr(c * d**m) for c, d in zip(Cf, Df)) / Fr(5**7)
    print(f"   m={m}: {s} = {float(s):.6g}")
print("   exact kappa^8 coefficient of Msym = 2*sum C d^8/(5^7*8!*8) =",
      2 * sum(c * d**8 for c, d in zip(Cf, Df)) / 5**7 / np.math.factorial(8) / 8
      if hasattr(np, 'math') else Fr(2 * sum(c * d**8 for c, d in zip(Cf, Df)), 5**7 * 40320 * 8))
print("   d_j mod 5 =", [d % 5 for d in Df], " (all +-1: this is why the twisted axis keeps the"
      " single-step form and the reduction of lat.py is exact)")

print("\n== A. static long-wave response R(k) = k^2/(G_h+M_h), h=1 (R413 2.4 / R415) ==")
for k in (0.2, 0.1, 0.05, 0.025):
    print(f"   k={k:<7} R={k*k/(LT.gsym(k)+LT.msym(k)):.9f}")
print("   box modes actually used, L=1000 and L=2000, h=1:")
for L in (1000, 2000):
    for n in (4, 8, 16, 32):
        k = 2 * np.pi * n / L
        print(f"   L={L} n={n:<3} k={k:.8f}  R={k*k/(LT.gsym(k)+LT.msym(k)):.9f}"
              f"  omega={np.sqrt(LT.gsym(k)+LT.msym(k)):.8f}  period={2*np.pi/np.sqrt(LT.gsym(k)+LT.msym(k)):.2f}")

print("\n== B. beta = M_h/G_h = the lattice violation of the flat direction ==")
print("   beta(k,h) = Msym(kh)/(Gsym(kh)/h^2) -> 23.1 k^6 h^8 ; chi_rad = Msym/(Gsym/h^2+Msym)")
print("   kap      h       Msym(kap)      chi_rad=Msym/omega^2     23.1*kap^6*h^2   Msym/kap^8")
rows = {}
for (n, L, h) in [(32, 1000, 1.0), (64, 1000, 1.0), (16, 1000, 1.0), (8, 1000, 1.0),
                  (16, 1000, 0.5), (32, 1000, 0.5), (8, 1000, 0.25), (32, 2000, 1.0)]:
    kap = 2 * np.pi * n / L
    M = LT.msym(kap); G = LT.gsym(kap) / h**2
    chi = M / (M + G)
    rows[(n, L, h)] = chi
    print(f"   {kap:.6f} {h:<6} {M:.9e}  {chi:.9e}  {23.1*kap**6*h**2:.6e}  {M/kap**8:.4f}")
print("   pre-registered control ratios (exact, including the finite-kappa symbol correction):")
print(f"   double k at fixed h=1  (kap 0.201062 -> 0.402124): {rows[(64,1000,1.0)]/rows[(32,1000,1.0)]:.4f}"
      f"   [asymptotic law: 64]")
print(f"   halve  k at fixed h=1  (kap 0.201062 -> 0.100531): {rows[(16,1000,1.0)]/rows[(32,1000,1.0)]:.6f}"
      f"   [asymptotic law: 1/64 = {1/64:.6f}]")
print(f"   halve  h at fixed physical k (kap 0.201062,h=1 -> 0.100531,h=0.5):"
      f" {rows[(16,1000,0.5)]/rows[(32,1000,1.0)]:.6f}   [asymptotic law: 1/256 = {1/256:.6f}]")
print(f"   box doubling at fixed kap,h (must not change chi): {rows[(32,2000,1.0)]/rows[(32,1000,1.0)]:.12f}")

print("\n== C. chi = <f|M|f>/<f|(M+G_h)|f> for the charged/massive modes (X3's 1/gamma^2 curve) ==")
print("   lowest |charge|=1 band; chi = 1 - (gradient fraction) = M/omega^2 = 1/gamma^2")
print("   qb*5/pi   h      omega^2        omega        chi          1-chi=G/omega^2")
for h in (1.0, 0.5, 0.25):
    lt = LT.Lat(1000, h)
    for f5 in (0.0, 0.25, 0.5, 0.75, 1.0):
        qb = np.pi * f5 / 5
        w2, mode = lt.bloch_mode(qb, which=0, charge=1)
        f = lt.place(qb, mode, 1.0)
        num = np.mean(f * lt.M(f)); den = np.mean(f * lt.hess_mv(f))
        print(f"   {f5:<9} {h:<6} {w2:.8f}  {np.sqrt(w2):.8f}  {num/den:.9f}   {1-num/den:.9f}"
              f"   (den/omega2-1 = {den/w2-1:+.1e})")

print("\n== D. the two hypotheses for X5, as a screening mass and as a response ==")
print("   H_flat  (flat direction exact, bath adiabatic at fixed action):  m^2 = e_bath*chi*(1-chi)")
print("   H_lift  (flat direction lifted, bath field amplitude frozen):   m^2 = <q M q> = e_bath*chi")
print("   cold charged bath (qb=0): chi = 1 exactly, so H_flat gives m^2 = 0 and H_lift m^2 = e_bath.")
for eb in (1e-3, 4e-3):
    for chi, name in ((1.0, 'cold qb=0'), (0.448, 'hot qb=pi/5 h=1')):
        m2f = eb * chi * (1 - chi); m2l = eb * chi
        print(f"   e_bath={eb:<7} {name:<16} m2(H_flat)={m2f:.3e}  m2(H_lift)={m2l:.3e}")
        for n in (4, 8, 16, 32):
            k = 2 * np.pi * n / 1000
            w2 = LT.gsym(k) + LT.msym(k)
            print(f"        k={k:.6f}: R(H_flat)={k*k/(w2+m2f):.6f}   R(H_lift)={k*k/(w2+m2l):.6f}")

print("\n== E. drift predictions (free background, periodic box) ==")
print("   exact identity: d^2<q>/dt^2 = -sigma, sigma = <q M F(q)>; <q>(t) = <q>_0 - chi*e_bath*t^2/2")
print("   cold bath chi=1 -> <q> = 1 - e_bath t^2/2, zero crossing at t=sqrt(2/e_bath)")
for eb in (1e-3, 4e-3, 1e-4):
    print(f"   e_bath={eb:<8} d2<q>/dt2 = {-eb:.3e}   zero crossing t = {np.sqrt(2/eb):.2f}")
print("   at fixed TOTAL bath energy, doubling the box halves e_bath and halves the rate.")
print("   massless-radiation bath: rate is chi_rad*e_bath, i.e. suppressed by the table-B factor.")
