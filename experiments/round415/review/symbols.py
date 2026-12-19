"""R415: lattice symbols of M and G on the neutral branch; reconcile R401 (h^8 at
fixed physical k) with R413 2.4 / article s26 (beta(k)=23.06 (kh)^6)."""
import numpy as np
from fractions import Fraction as Fr

D=[1,4,6,9,11,14,16]; C=[73920,13860,-9240,-2464,2016,264,-231]
print("== stencil moments  sum_j C_j d_j^m / 5^7 ==")
for m in (0,2,4,6,8,10):
    s=sum(Fr(c*d**m) for c,d in zip(C,D))/Fr(5**7)
    print(f"   m={m:2d}: {s}   = {float(s):.6g}")

# ---- neutral branch symbol of M on ONE axis, at lattice momentum kappa = k h ----
# refine.py: M(f) = [6 f - sum_j (C_j/5^7)(roll(+d)+roll(-d)) over BOTH axes
#                    - counter terms] / 8.   On the neutral (counter-independent)
# sector the counter part contributes -2f, leaving 4f from the on-site piece.
def Msym(kap):           # one axis varying, the other uniform
    s=4.0
    for c,d in zip(C,D):
        s-= (c/5**7)*(2*np.cos(kap*d)+2)
    return s/8
print("\n== M symbol, neutral branch, one axis ==")
print("   M(0) =",Msym(0.0))
for kap in (0.2,0.1,0.05,0.025):
    print(f"   kappa={kap:<6} M={Msym(kap):.6e}  M/kappa^8={Msym(kap)/kap**8:.6f}")
coef=2*sum(c*d**8 for c,d in zip(C,D))/5**7/np.math.factorial(8)/8 if hasattr(np,'math') else None
import math
coef=2*sum(c*d**8 for c,d in zip(C,D))/5**7/math.factorial(8)/8
print(f"   analytic kappa^8 coefficient = 2*sum C d^8/(5^7*8!*8) = {coef:.6f}")

def Gsym(kap):           # refine.py G, one axis, WITHOUT the 1/h^2
    t=2-2*np.cos(5*kap)
    return t/25+(2*t-2*t*np.cos(5*kap))/300
print("\n== G symbol / h^2 (i.e. in units of k^2 = (kappa/h)^2) ==")
for kap in (0.2,0.1,0.05):
    print(f"   kappa={kap:<6} G={Gsym(kap):.6e}  G/kappa^2={Gsym(kap)/kap**2:.6f}")

print("\n== dispersion of the neutral branch:  omega^2 = G_h(k) + M_h(k) ==")
print("   G_h(k) = Gsym(kh)/h^2 -> k^2 (1 + O((5kh)^4/12))      [carries 1/h^2]")
print("   M_h(k) = Msym(kh)     -> 23.06 (kh)^8                 [carries NO 1/h^2]")
print("   => relative coupling beta = M_h/G_h = 23.06 (kh)^8/k^2 = 23.06 k^6 h^8")
print("                                                       = 23.06 (kh)^6 * h^2")
for h in (1,.5,.25,.125,.0625):
    k=0.1
    print(f"   h={h:<7} beta(k=0.1) = {Msym(k*h)/(Gsym(k*h)/h**2):.6e}   23.06*(k h)^6 = {23.06*(k*h)**6:.6e}"
          f"   23.06*k^6*h^8 = {23.06*k**6*h**8:.6e}")
print("   -> beta falls as h^8 at fixed physical k (R401's measured 7.77/7.94/7.98),")
print("      and as k^6 at fixed spacing. The literal formula 23.06*(kh)^6 is the")
print("      fixed-spacing power law with the h^2 dropped; it is right only at h=1.")

print("\n== static response k^2/(G_h+M_h) at h=1, reproducing R413 2.4 ==")
for k in (0.2,0.1,0.05):
    v=k**2/(Gsym(k)+Msym(k)); print(f"   k={k:<6} {v:.6f}   (R413: 1.0090, 1.00066, 1.000043)")
