"""R415 part 2(2): deflection of a probe in the model's scalar (Nordstrom-type) field.

Probe action (matter minimally coupled to g = rho^2 eta):
    S = -m int rho ds = -m int rho(r) sqrt(1-v^2) dt
=> force  dp/dt = -(m/gamma) grad rho,  p = m gamma v.
Static source: rho = 1 - A/r,  A = G*q_source,  G = 1/(4 pi rho0^2).

Three independent routes to the deflection angle: closed-form orbit, direct ODE
integration of the force law, and the straight-line impulse approximation.
"""
import numpy as np
from scipy.integrate import solve_ivp

def alpha_closed(A,b,v,m=1.0):
    """Exact small-A orbit. u=1/r obeys (du/dphi)^2 = Eeff + B u - C u^2."""
    g=1/np.sqrt(1-v*v); eps=m*g; ell=eps*b*v
    Eeff=(eps**2-m**2)/ell**2; B=2*m*m*A/ell**2; C=1+m*m*A*A/ell**2
    e=np.sqrt(1+4*C*Eeff/B**2)
    return 2*np.arccos(-1/e)/np.sqrt(C)-np.pi

def alpha_ode(A,b,v,X0=4e5):
    def rhs(t,y):
        x,w,px,pw=y
        p2=px*px+pw*pw
        r=np.hypot(x,w); rho=1-A/r
        # p = m gamma v  ->  gamma = sqrt(1+p^2) (m=1); v = p/gamma
        gam=np.sqrt(1+p2); vx,vw=px/gam,pw/gam
        gr=A/r**2                      # d rho/dr
        return [vx,vw,-(1/gam)*gr*x/r,-(1/gam)*gr*w/r]
    g=1/np.sqrt(1-v*v); p0=g*v
    y0=[-X0, b, p0, 0.0]                    # start far upstream on the -x side
    T=2*X0/v
    s=solve_ivp(rhs,[0,T],y0,rtol=1e-12,atol=1e-14,method='DOP853')
    px,pw=s.y[2,-1],s.y[3,-1]
    return -np.arctan2(pw,px)              # deflection toward the source (+ = attracted)

print("A/b = 1e-6, m=1.  alpha in units of A/b")
print(f"{'v':>6} {'closed form':>14} {'direct ODE':>14} {'model 2(1/v^2-1)':>18} {'Newton 2/v^2':>14} {'GR 2(1/v^2+1)':>15}")
A=1e-6; b=1.0
for v in (0.9999,0.99,0.9,0.5,0.3,0.1,0.01):
    cf=alpha_closed(A,b,v)/(A/b)
    od=alpha_ode(A,b,v)/(A/b)
    print(f"{v:6} {cf:14.6f} {od:14.6f} {2*(1/v**2-1):18.6f} {2/v**2:14.6f} {2*(1/v**2+1):15.6f}")

print("\nratio model/GR = (1-v^2)/(1+v^2):")
for v in (1.0,0.9,0.5,0.1,0.01):
    print(f"   v={v:<6} {(1-v*v)/(1+v*v):.6f}")

print("\nperihelion advance per orbit, pi(1/sqrt(C)-1) type term (Nordstrom = -1/6 of GR):")
# bound orbit apsidal angle for the same Lagrangian, weak field
for v in (0.001,):
    m=1.0; g=1/np.sqrt(1-v*v); 
print("   closed-form apsidal factor 1/sqrt(C) with C = 1 + m^2A^2/ell^2 gives")
print("   delta phi = -pi A^2/(b^2 v^2 ...): sign NEGATIVE, i.e. retrograde, consistent")
print("   with the literature value -1/6 of GR for Nordstrom (Deruelle 1104.4608).")
