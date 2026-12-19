"""Round 415 review: small CPU checks backing the numbered claims in report.md.
Run: uv run --with numpy --with scipy --with sympy python checks.py"""
import numpy as np, math
from fractions import Fraction
np.set_printoptions(precision=6, suppress=False, linewidth=140)

print("== 1. R398 refinement exponents (log2 of successive ratios)")
sets = {
 "nested, box18 (article)": [7.97385, 0.69940, 0.04422, 0.002851, 0.000179],
 "nested, box18 (results)": [0.07973851, 0.00699395, 0.00044220, 0.0000285116, 0.00000179039],
 "nested, box12":           [0.07973851, 0.00699394, 0.00044215, 2.81992610e-05, 8.14070466e-07],
 "error 2, box12":          [0.06802452, 0.01518146, 0.00148278, 1.04295704e-04, 6.69674281e-06],
 "error 3, box12":          [0.10545352, 0.02135367, 0.00192217, 1.35358612e-04, 8.71473282e-06],
 "nested mu=1, box12":      [0.01209604, 0.00089206, 5.87410789e-05, 3.52334376e-06, 1.38809535e-06],
}
for k, v in sets.items():
    v = np.array(v); print(f"  {k:26s}", np.log2(v[:-1] / v[1:]))
v = np.array(sets["nested, box18 (results)"]); h = np.array([1, .5, .25, .125, .0625])
for lo in (0, 1, 2):
    p = np.polyfit(np.log(h[lo:]), np.log(v[lo:]), 1); print(f"  least-squares slope using h<= {h[lo]}: {p[0]:.4f}")
# is a pure c*h^4 law adequate? fit e = a h^4 + b h^6 on the three finest and predict the coarser two
A = np.array([[x**4, x**6] for x in h[2:]]); a, b = np.linalg.lstsq(A, v[2:], rcond=None)[0]
print("  a h^4 + b h^6 from three finest: a=%.5g b=%.5g ; predicted h=1/2: %.5g (measured %.5g), h=1: %.5g (measured %.5g)"
      % (a, b, a*.5**4+b*.5**6, v[1], a+b, v[0]))

print("== 2. R401 light-like source exponents")
s = np.array([0.001548, 7.094e-6, 2.889e-8, 1.140e-10]); print("  ", np.log2(s[:-1]/s[1:]))

print("== 3. Stencils")
# G(k) = v/25 + v^2/300, v = 4 sin^2(5k/2)
k = np.array([.2, .1, .05, .025])
G = lambda k: (lambda v: v/25 + v*v/300)(4*np.sin(2.5*k)**2)
print("   (G-k^2)/k^6 at k=.2,.1,.05,.025:", (G(k)-k**2)/k**6, " (series: -6.9444 = -(5/2)^6*32/1125)")
# M links: signed lengths, weights with moments 1..6 = 0 and sum 5^7
L = [1, -4, 6, -9, 11, -14, 16]
import sympy as sp
w = sp.symbols('w0:7')
sol = sp.solve([sum(w[i]*sp.Integer(L[i])**n for i in range(7)) - (78125 if n == 0 else 0) for n in range(7)], w)
print("   unique weights with sum 5^7 and vanishing moments 1..6:", [sol[x] for x in w])
print("   7th and 8th moments:", sum(sol[w[i]]*L[i]**7 for i in range(7)), sum(sol[w[i]]*L[i]**8 for i in range(7)))

print("== 4. Cell gaps (reduced 5x5 Harper blocks, round412 notation) and free-wave lattice clock artifact")
def Mr(r):
    x = np.arange(5); U = np.roll(np.eye(5), 1, axis=0)
    return (np.diag(4 - 2*np.cos(2*np.pi*r*x/5)) - U - U.T)/8
gap = {r: math.sqrt(np.linalg.eigvalsh(Mr(r))[0]) for r in (1, 2)}
print("   gaps: pattern1 %.6f  pattern2 %.6f (R406 quotes 0.415627 for pattern 2)" % (gap[1], gap[2]))
def artifact(m, v, h=1.0):
    # exact for the dispersion w^2 = m^2 + G(hk)/h^2: find k with group velocity v, compare co-moving frequency w - v k with m sqrt(1-v^2)
    from scipy.optimize import brentq
    W = lambda k: math.sqrt(m*m + G(h*k)/h**2)
    vg = lambda k: (W(k+1e-6) - W(k-1e-6))/2e-6
    kk = brentq(lambda k: vg(k) - v, 1e-6, 0.5/h)
    return kk, (W(kk) - v*kk)/(m*math.sqrt(1-v*v)) - 1
for r in (1, 2):
    for v in (.22, .31):
        for h in (1, 700/540 and 540/700, .5):
            kk, e = artifact(gap[r], v, h)
            print("   pattern %d v=%.2f h=%.4f: k=%.4f  moving/rest rate error from linear dispersion = %+.3e (%.4f percentage points)" % (r, v, h, kk, e, 100*e))
print("   leading formula -(c6/2) h^4 k^6/m^2 with c6=6.9444, k=m gamma v: pattern 2, v=.31:",
      -6.9444/2*(gap[2]/math.sqrt(1-.31**2)*.31)**6/gap[2]**2)
print("   measured R395/R397 discrepancies: 0.28,0.48 (h=1) -> 0.22,0.15 (h=0.771) at v=.31; 0.246,0.059 -> 0.181,0.095 at v=.22")
print("   ratios:", .2233/.2812, .1502/.4808, .1809/.2464, .0949/.0591, " pure h^4 would give", (540/700)**4)
print("   comparator mismatch scale 6 x (gamma-1), x=0.016, 0.022, v=.31:", [6*x*(1/math.sqrt(1-.31**2)-1) for x in (.016, .022)])

print("== 5. Exchange kernels on conserved stresses (signature -+++), K_d = d T.S + (1-d) trT trS")
eta = np.diag([-1., 1, 1, 1])
dot = lambda T, S: np.einsum('ab,cd,ac,bd->', T, S, eta, eta)
tr = lambda T: np.einsum('ab,ab->', T, eta)
Kd = lambda d, T, S: d*dot(T, S) + (1-d)*tr(T)*tr(S)
def beam(n): u = np.array([1., *n]); return np.outer(u, u)
def dust(v): u = np.array([1., *v]); return np.outer(u, u)   # x x with x=(1,v): rest for v=0
rest = dust([0, 0, 0]); bp = beam([0, 0, 1]); bm = beam([0, 0, -1])
for name, K in [("scalar d=0", lambda T, S: Kd(0, T, S)), ("massive FP d=3/2", lambda T, S: Kd(1.5, T, S)), ("GR d=2", lambda T, S: Kd(2, T, S)),
                ("six link scalars  sum_ij T_ij S_ij", lambda T, S: np.sum(T[1:, 1:]*S[1:, 1:])),
                ("lapse scalar  T00 S00", lambda T, S: T[0, 0]*S[0, 0])]:
    x = dust([.6, 0, 0])
    print("   %-36s rest-rest %.3f  light-rest %.3f  K++ %.3f  K+- %.3f  K(xx,xx)@v=.6 %.4f (ideal clock law %.4f)" %
          (name, K(rest, rest), K(bp, rest), K(bp, bp), K(bp, bm), K(x, x), (1-.36)**2))
# massive Fierz-Pauli numerator T.S - trT trS/3, normalised to rest-rest = 1
Kfp = lambda T, S: (dot(T, S) - tr(T)*tr(S)/3)/(2/3)
print("   massive FP numerator normalised: light-rest", Kfp(bp, rest), " = K_{3/2}:", Kd(1.5, bp, rest), "; random check",
      (lambda T, S: Kfp(T, S) - Kd(1.5, T, S))(*(lambda A, B: (A+A.T, B+B.T))(np.random.rand(4, 4), np.random.rand(4, 4))))
# two-body 1PM scattering numerator: K_d(u1u1,u2u2) = d sigma^2 + (1-d)
for sg in (1.05, 1.25, 2.0):
    v = math.sqrt(1-1/sg**2); u1 = dust([0, 0, 0]); u2 = sg*sg*dust([v, 0, 0])  # gamma^2 (1,v)(1,v) = u u
    print("   sigma=%.2f: K_0=%.4f  K_2=%.4f (2 sigma^2-1=%.4f)" % (sg, Kd(0, u1, u2), Kd(2, u1, u2), 2*sg*sg-1))
print("   Brans-Dicke map d=(2w+3)/(w+2):", {w_: (2*w_+3)/(w_+2) for w_ in (-1.5, 0, 1, 1e5)})

print("== 6. Test-body orbits in g = rho^2 eta, rho = 1 - mu/r (exact exterior of R404/R405)")
from scipy.integrate import solve_ivp
def orbit(mu, r0, vt, T):
    # H = sqrt(p^2 + rho^2) (unit mass); integrate Hamilton's equations in the plane
    def f(t, y):
        x, yv, px, py = y; r = math.hypot(x, yv); rho = 1 - mu/r; H = math.sqrt(px*px+py*py+rho*rho)
        d = rho*mu/r**3/H
        return [px/H, py/H, -d*x, -d*yv]
    rho0 = 1 - mu/r0; g = 1/math.sqrt(1-vt*vt)
    return solve_ivp(f, [0, T], [r0, 0, 0, rho0*g*vt], rtol=1e-11, atol=1e-13, dense_output=True), rho0*g*vt*r0
mu, r0 = 1.0, 200.0; vt = 0.06
sol, Lz = orbit(mu, r0, vt, 4.0e4)
t = np.linspace(0, 4.0e4, 800001); X = sol.sol(t); r = np.hypot(X[0], X[1]); ph = np.unwrap(np.arctan2(X[1], X[0]))
i = [j for j in range(1, len(r)-1) if r[j] > r[j-1] and r[j] >= r[j+1]]   # apoapsis passages (start is one)
adv = (ph[i[0]] - ph[0]) - 2*math.pi   # i[0] is the first return to apoapsis
print("   periapsis advance per orbit: numeric %.6e, exact 2pi(1/sqrt(1+mu^2/L^2)-1) = %.6e, -pi mu/p = %.6e, GR would be %+.6e" %
      (adv, 2*math.pi*(1/math.sqrt(1+mu*mu/Lz**2)-1), -math.pi*mu*mu/Lz**2, 6*math.pi*mu*mu/Lz**2))
def deflect(mu, b, v):
    g = 1/math.sqrt(1-v*v); x0 = -2.0e5
    def f(t, y):
        x, yv, px, py = y; r = math.hypot(x, yv); rho = 1 - mu/r; H = math.sqrt(px*px+py*py+rho*rho); d = rho*mu/r**3/H
        return [px/H, py/H, -d*x, -d*yv]
    s = solve_ivp(f, [0, 4.0e5/v], [x0, b, g*v*(1-mu/math.hypot(x0, b)), 0], rtol=1e-12, atol=1e-12)
    return -math.atan2(s.y[3, -1], s.y[2, -1])
for v in (.3, .6, .9):
    th = deflect(1.25, 100., v); L = v/math.sqrt(1-v*v)*100; kap = math.sqrt(1+1.25**2/L**2); A = 1.25/(L*L*kap*kap)
    e = math.sqrt(1+1/(A*kap*100)**2); exact = 2/kap*math.acos(-1/e) - math.pi
    print("   v=%.1f b=100 mu=1.25: deflection numeric %.6f, closed form %.6f, 1PM 2mu(1-v^2)/(b v^2) = %.6f, Newton %.6f, GR %.6f" %
          (v, th, exact, 2*1.25*(1-v*v)/(100*v*v), 2*1.25/(100*v*v), 2*1.25*(1+v*v)/(100*v*v)))

print("== 7. Coordinator addendum: moving scalar charge (G = 1/4pi, C = rest energy m)")
from scipy.integrate import quad
for v in (.3, .6, .9):
    g = 1/math.sqrt(1-v*v); b = 50.; mA, mB = 1.7, 2.3
    # impulse on resting B from the boosted Coulomb field of A:  rho_A = 1 - mA/(4 pi sqrt(g^2 v^2 t^2 + b^2))
    I1 = quad(lambda t: mB*mA/(4*math.pi)*b/(g*g*v*v*t*t+b*b)**1.5, -np.inf, np.inf)[0]
    # impulse on moving A in the static field of B: dp/dt = -(mA/g) grad rho_B  (from L = -m rho sqrt(1-v^2), straight path)
    I2 = quad(lambda t: (mA/g)*mB/(4*math.pi)*b/(v*v*t*t+b*b)**1.5, -np.inf, np.inf)[0]
    mono = quad(lambda mu_: 1/math.sqrt(1+(g*g-1)*mu_*mu_), 0, 1)[0]
    print("   v=%.1f: impulse on rest body %.8f, on moving body %.8f, 2 G mA mB/(b g v) = %.8f ; GR/this = 2g^2-1 = %.3f ; "
          "instantaneous monopole of boosted field / C = %.5f (atanh(v)/(g v) = %.5f), time-averaged source / C = 1/g = %.5f, per energy 1-v^2 = %.3f"
          % (v, I1, I2, 2*mA*mB/(4*math.pi*b*g*v), 2*g*g-1, mono, math.atanh(v)/(g*v), 1/g, 1-v*v))
D, a, T2, G2, V = sp.symbols('D a T2 G2 V')   # T2 = X_t^2, G2 = |grad X|^2 ; D spacetime dimensions
e = (T2+G2)/2 + V; trPi = G2 + (D-1)*((T2-G2)/2 - V); dXXt = T2 - G2 - 4*V
expr = sp.expand(e - trPi + a*dXXt)
sola = sp.solve([expr.coeff(T2), expr.coeff(G2)], a)
print("   D-dimensional dilation identity: e - tr Pi + a d<X X_t>/dt has no kinetic terms iff a =", sola[a], "; leftover =", sp.factor(expr.subs(a, sola[a])))
