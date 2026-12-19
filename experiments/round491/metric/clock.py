import numpy as np
from scipy.linalg import eigh_tridiagonal
def solve(p,h,mu,wrong=False):
    # Spherical reflecting shell between 100 and 125, A=9. Dirichlet on field.
    r=np.linspace(100.,125.,1+round(25/h))
    rho=(1-(p+1)*9/r)**(1/(p+1))
    c=rho**p
    rp=9/(r*r*c)
    # radial coordinate field chi itself, volume r².
    def discrete(stiffness,potential,inertia):
        links=(stiffness[1:]+stiffness[:-1])/(2*h*h)
        w=inertia[1:-1]
        diag=(links[1:]+links[:-1]+potential[1:-1])/w
        off=-links[1:-1]/np.sqrt(w[1:]*w[:-1])
        return np.sqrt(eigh_tridiagonal(diag,off,eigvals_only=True,select='i',select_range=(0,2)))
    actual=discrete(r*r*c*c,r*r*(mu*rho**2+p*rho**(2*p-2)*rp*rp),r*r)
    f=rho**(1 if wrong else p)
    metric=discrete(r*r*rho**2/f,r*r*mu*rho**4/f**3,r*r*rho**2/f**3)
    return actual,metric
print('power h mass² lowest freq max_rel vs metric max_rel vs wrong')
for p in (0,2):
    for h in [.5,.25,.125,.0625,.03125]:
        for mu in [0,.129194001357,.172745751406,.862764129]:
            a,b=solve(p,h,mu)
            _,w=solve(p,h,mu,True)
            print(p,h,mu,'%.10g'%a[0],'%.5g'%max(abs(a/b-1)),'%.5g'%max(abs(a/w-1)))
