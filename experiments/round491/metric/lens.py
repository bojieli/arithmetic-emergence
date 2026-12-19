import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
def ray(p,v,A,b):
    # asymptotic momentum fixed at 1
    def n(t):
        r=(1-(p+1)*A*t/b)**(1/(p+1))
        return (1+(1/v**2-1)*(1-r*r))**.5/r**p
    turning=brentq(lambda t:n(t)-t,.5,1.5)
    def integrand(x):
        t=turning*(1-x*x)
        return 2*x*turning/np.sqrt(n(t)**2-t*t)
    return 2*quad(integrand,0,1,epsabs=1e-11)[0]-np.pi
def lens(p,v,A,b,ells,inner,step,outer):
    l0,l=np.array([(l,l+i) for l in ells for i in [-1,1]]).T
    k=(l0+.5)/b
    mass=k*np.sqrt(v**-2-1)
    omega=k/v
    dr=step/max(k)
    # dimensionless radial field times 1/r. radial massless or transverse massive.
    r=inner*b +dr*np.arange(int((outer-inner)*b/dr)+4)
    rho=(1-(p+1)*A/r)**(1/(p+1))
    # radial displacement chi with self-adjoint radial differential expression
    # (r² c² chi')' +(r²(ω²−m²ρ²−W)−l(l+1)c²)chi=0
    c=rho**p
    d=A/(r**2*c)
    W=p*rho**(2*p-2)*d*d
    if v==1:
        # radial W from linearized s-force; δr_tt=c Δ(cδr) on this background
        W=c*p*rho**(p-2)*d*d
    # use Numerov variable y=r*c*chi. add Δc/c from transformation
    Q=(omega[None,:]**2-mass[None,:]**2*rho[:,None]**2-W[:,None])/c[:,None]**2
    Q+=p*(d/rho)[:,None]**2
    Q-=(l*(l+1))[None,:]/r[:,None]**2
    # vectorized real mode integration by stacking identical centrifugal reference
    Q0=k[None,:]**2-(l*(l+1))[None,:]/r[:,None]**2
    Q=np.stack((Q,Q0),axis=2)
    fac=1+dr**2*Q/12
    y=np.empty_like(Q)
    y[0]=1.
    y[1]=(r[1]/r[0])**(l[:,None]+1)
    for i in range(1,len(r)-1):
        y[i+1]=((12-10*fac[i])*y[i]-fac[i-1]*y[i-1])/fac[i+1]
    def angle(i):
        der=(8*(y[i+1]-y[i-1])-(y[i+2]-y[i-2]))/(12*dr)
        slope=(Q[i+1]-Q[i-1])/(8*dr*Q[i])
        t=np.angle(der+slope*y[i]+1j*np.sqrt(Q[i])*y[i])
        diff=(t[:,0]-t[:,1]).reshape(-1,2)
        return np.angle(np.exp(1j*(diff[:,0]-diff[:,1])))
    return angle(len(r)//2),angle(len(r)-3)
if __name__=='__main__':
    ells=[30,60,120]
    print('p v A/b inner step ray ratio; partial wave ratios 30,60,120 at outer radii ~40b and 80b')
    for p,v in [(0,1.),(0,.6),(2,1.),(2,.6)]:
        for inner,step in [(.3,.13),(.42,.065)]:
            A=.2;b=100.
            ang,ang2=lens(p,v,A,b,ells,inner,step,80)
            print(p,v,A/b,inner,step,ray(p,v,A,b)*b/(2*A),ang*b/(2*A),ang2*b/(2*A),flush=True)
    print('p v A/b ray ratio')
    for v in [1.,.9,.6,.4]:
        for a in [.002,.001,.0001,.00001]:
            print(2,v,a,ray(2,v,a,1)/(2*a))
