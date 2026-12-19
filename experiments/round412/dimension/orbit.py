# Test body of mass M*rho in the exact harmonic exterior rho = 1 - A/r^(d-2) (d>=3), rho = 1 + A ln r (d=2).
# H = sqrt(p_r^2 + L^2/r^2 + M^2 rho^2).  Analytic: circular orbit at x=1-rho has L^2 = M^2 p x(1-x) r^2, p=d-2,
# epicyclic ratio kappa^2/Omega^2 = ((2-p) + 2x(p-1))/(1-x): stable iff x > (p-2)/(2(p-1)).
import numpy as np
from scipy.integrate import solve_ivp
def rho(r,d,A):return 1+A*np.log(r) if d==2 else 1-A/r**(d-2)
def drho(r,d,A):return A/r if d==2 else (d-2)*A/r**(d-1)
def run(d,x,eps=0.01,norb=300):
    p=d-2
    if d==2:A=x;r0=1.;L2=r0**3*rho(r0,d,A)*drho(r0,d,A);pred=None   # x = A is the log slope here
    else:
        r0=1.;A=x*r0**p;L2=p*x*(1-x)*r0**2;pred=((2-p)+2*x*(p-1))/(1-x)
    def f(t,y):
        r,pr=y;E=np.sqrt(pr*pr+L2/r**2+rho(r,d,A)**2)
        return [pr/E,(L2/r**3-rho(r,d,A)*drho(r,d,A))/E]
    E0=np.sqrt(L2/r0**2+rho(r0,d,A)**2);Om=np.sqrt(L2)/(r0**2*E0);T=2*np.pi/Om*norb
    ev=lambda t,y:(y[0]-3*r0)*(y[0]-0.02*r0) if d==2 else (y[0]-3*r0)*(rho(y[0],d,A)-1e-3);ev.terminal=True
    s=solve_ivp(f,[0,T],[r0*(1+eps),0.],rtol=1e-10,atol=1e-12,events=ev,max_step=2*np.pi/Om/40)
    r=s.y[0];stable=s.status==0 and r.max()<r0*(1+3*eps) and r.min()>r0*(1-3*eps)
    # measured kappa/Omega from zero crossings of pr
    pr=s.y[1];zc=s.t[1:][(pr[:-1]<0)&(pr[1:]>=0)]
    meas=(2*np.pi/np.mean(np.diff(zc))/Om)**2 if len(zc)>3 and stable else float('nan')
    return pred,meas,stable,r.min()/r0,r.max()/r0,s.t[-1]/(2*np.pi/Om),1-E0
print('# d  x=1-rho  predicted kappa2/Omega2  measured  stable  rmin/r0 rmax/r0  orbits_completed  orbit_binding(1-E/M)')
for d in [2,3,4,5,6]:
    for x in [0.001,0.01,0.05,0.1,0.2,0.3,0.4,0.6,0.8]:
        pred,meas,st,a,b,n,be=run(d,x)
        print(d,x,'%s'%('log' if pred is None else '%.5f'%pred),'%.5f'%meas,'STABLE' if st else 'UNSTABLE','%.4f %.4f %.1f %.3e'%(a,b,n,be),flush=True)
