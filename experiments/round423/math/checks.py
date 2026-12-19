# Symbolic checks for round423/math/verify.md.  python3 checks.py
import sympy as sp

# ---- Claim 3: reparametrized law, n = 3, generic lambda(Q,P)
n = 3
q = sp.symbols('q1:4'); p = sp.symbols('p1:4')
U = sp.Function('U')(*q); lam = sp.Function('lam')(*q, *p)
def ddt(f):  # derivative along the flow of H = p.p/2 + U
    return sum(sp.diff(f, q[i])*p[i] - sp.diff(f, p[i])*sp.diff(U, q[i]) for i in range(n))
for i in range(n):
    Qs = ddt(q[i])/lam
    Qss = ddt(Qs)/lam
    mu = ddt(lam)/lam**3
    assert sp.simplify(Qss - (-sp.diff(U, q[i])/lam**2 - mu*p[i])) == 0
print("claim 3 formula Q_ss = -grad U/lam^2 - mu P, mu = {lam,H}/lam^3 : OK")

# ---- Claim 3, n = 1 counterexample: lam = 1/sqrt(H+U), Utilde = U^2
x, y = sp.symbols('x y', real=True)
u = sp.Function('u', positive=True)(x)
H1 = y**2/2 + u
d1 = lambda f: sp.diff(f, x)*y - sp.diff(f, y)*sp.diff(u, x)
l1 = 1/sp.sqrt(H1 + u)
xs = d1(x)/l1; xss = d1(xs)/l1
assert sp.simplify(xss + sp.diff(u**2, x)) == 0
assert sp.simplify(d1(l1)) != 0
print("n=1 counterexample: lam=(H+U)^(-1/2) gives q_ss = -d(U^2)/dq, lam not conserved : OK")
# general family lam^2 = p^2 / (2(Phi(H)-Phi(U))), check with Phi = exp
Phi = sp.exp
yp = sp.symbols('yp', positive=True)                 # branch p > 0 (p < 0 follows from p -> -p symmetry)
Hp = yp**2/2 + u
dp = lambda f: sp.diff(f, x)*yp - sp.diff(f, yp)*sp.diff(u, x)
l2 = yp/sp.sqrt(2*(Phi(Hp) - Phi(u)))
xs = dp(x)/l2; xss = dp(xs)/l2
assert sp.simplify(xss + sp.diff(Phi(u), x)) == 0
print("n=1 family with Phi=exp : OK")

# ---- Claim 3, n = 2: tangential/normal bookkeeping
a1, a2, b1, b2, ph = sp.symbols('a1 a2 b1 b2 phi', real=True)
e = sp.Matrix([sp.cos(ph), sp.sin(ph)]); en = sp.Matrix([-sp.sin(ph), sp.cos(ph)])
a = sp.Matrix([a1, a2]); b = sp.Matrix([b1, b2])   # a = grad U, b = grad Utilde at a fixed Q
r = (b.dot(en))/(a.dot(en))                         # r = lam^-2 from the normal component
LHS = b.dot(e) - a.dot(e)*r                         # tangential component of grad Utilde - grad U/lam^2
RHS = a.dot(en)*sp.diff(r, ph)/2                    # = -(a.en) lam_phi/lam^3  (|P|-independent part of mu|P|)
D = a1*b2 - a2*b1
assert sp.simplify(LHS*a.dot(en) + D) == 0
assert sp.simplify(RHS*a.dot(en) - D/2) == 0
print("n=2: LHS = -D/(a.en), RHS = +D/(2 a.en), D = a x b  => D = 0 : OK")

# ---- Claim 2: uniform time form
# dt = (P.dQ - gradU.dP)/(P.P + gradU.gradU) evaluates to dt on the flow (trivial); expansion near a turning point
g, tau = sp.symbols('g tau', positive=True)
sigma = g*tau**2/2                                   # arc length from the turning point, |grad U| = g
assert sp.simplify(sp.integrate(1/sp.sqrt(2*g*sp.Symbol('s', positive=True)), (sp.Symbol('s', positive=True), 0, sigma)) - tau) == 0
print("claim 2: int_0^sigma ds/sqrt(2 g s) = tau at a turning point : OK")

# ---- Claim 6: boost
t, w, v = sp.symbols('t w v', real=True); gam = 1/sp.sqrt(1 - v**2)
wp = gam*(w - v*t); tp = gam*(t - v*w)
assert sp.simplify(wp.subs(w, v*t)) == 0 and sp.simplify(tp.subs(w, v*t) - t/gam) == 0
f = sp.Function('f')
F = f(wp, tp)
box = sp.diff(F, t, 2) - sp.diff(F, w, 2)
W, T = sp.symbols('W T')
box0 = (sp.diff(f(W, T), T, 2) - sp.diff(f(W, T), W, 2))
assert sp.simplify(box.doit() - box0.subs({W: wp, T: tp}).doit()) == 0
print("claim 6: (vt,t) -> (0,t/gamma); d'Alembertian invariant : OK")

# ---- Claim 7: orbit formula
rr, C, d, X = sp.symbols('r C d x', positive=True)
rho = 1 - C/rr**(d - 2)
ratio = 3 + rr*sp.diff(rho, rr, 2)/sp.diff(rho, rr) + rr*sp.diff(rho, rr)/rho
ratio = sp.simplify(ratio.subs(C, X*rr**(d - 2)))
assert sp.simplify(ratio - ((4 - d) + 2*X*(d - 3))/(1 - X)) == 0
E2 = sp.simplify((rho*(rho + rr*sp.diff(rho, rr))).subs(C, X*rr**(d - 2)))
assert sp.simplify(E2 - (1 - X)*(1 + (d - 3)*X)) == 0
print("claim 7: kappa^2/Omega^2 = [(4-d)+2x(d-3)]/(1-x);  E^2/m^2 = (1-x)(1+(d-3)x) : OK")
for dd in (3, 4, 5, 6):
    print("  d=%d ratio=%s  stable for x > %s ; E<m for x > %s" % (dd, sp.factor(ratio.subs(d, dd)),
          sp.Rational(dd - 4, 2*(dd - 3)) if dd > 4 else 0, sp.Rational(dd - 4, dd - 3) if dd > 4 else 0))
for dd in (sp.Rational(5, 2), 3, sp.Rational(13, 4), sp.Rational(7, 2)):
    print("  d=%s  2/(4-d) = %s" % (dd, sp.nsimplify(2/(4 - dd))))
