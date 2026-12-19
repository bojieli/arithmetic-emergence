import numpy as np
from scipy.integrate import quad
from scipy.special import erfcx
from scipy.optimize import minimize_scalar
m=np.sqrt((5-np.sqrt(5))/16)
mu=.2536*np.sqrt(.1291940014)
def F(d,s):
    if s==0:return 1/(d-2) if d>2 else np.inf
    # t=exp(y)-1 in Schwinger parameter integral
    return quad(lambda y:.5*np.exp((1-d/2)*y-s*s*np.expm1(y)/2),0,np.log1p(100/s**2),epsabs=1e-18,epsrel=1e-12)[0]
def Q(d,R,u):
    return d*(2*np.pi)**(d/2)*R**(d-4)/(2*m**3*F(d,R*u))
def power(f,r):
    return np.log2(f(2*r)/f(r))
if __name__=='__main__':
    print('m, mu',m,mu)
    print('d, low-s exponent Qcrit, high-s exponent Qcrit, threshold over s=1e-5..1e5, s*')
    for d in range(1,7):
        q=lambda s:Q(d,s/mu,mu)
        r=minimize_scalar(lambda x:q(np.exp(x)),bounds=(-5*np.log(10),5*np.log(10)),method='bounded')
        print(d,power(q,1e-5),power(q,1e4),r.fun,np.exp(r.x))
    print('d=3, mu, Rcrit, Qcrit, alternative Qcrit')
    for u in mu*np.array([1,.5,.25,.125,.0625,.03125,.015625]):
        q=lambda s:Q(3,s/u,u)
        r=minimize_scalar(q,bounds=(.01,10),method='bounded')
        s=r.x
        f=1-s*np.sqrt(np.pi/2)*erfcx(s/np.sqrt(2))
        alt=r.fun*F(3,s)/f
        assert abs(alt/r.fun-1)<1e-10
        print(3,u,s/u,r.fun,alt)
    print('massless d3 Q,Ropt, fractional binding')
    for j in (1,2,4,8,38.39578):
        energy=lambda R:3/(4*m*R**2)-m*m*j*F(3,0)/(2*(2*np.pi)**1.5*R)
        v=minimize_scalar(lambda x:energy(np.exp(x)),bounds=(0,15),method='bounded')
        print(j,np.exp(v.x),-v.fun/m)
