from functools import lru_cache
from coefficients import *
@lru_cache(None)
def drift(n,asq,bsq):
    r,*_=get(n);waves=[]
    for h,w in enumerate(r['modes']):
        level=math.sqrt(asq if h==0 else bsq)
        waves.append(w[:3]+[level*z for z in w[3:]])
    c=test(dict(r,modes=waves,dress=False,forecast=[0.]),1)
    return c
def unit(n,D,P=None,steps=4096):
    r,t,p,S,ds,H,dh=get(n);total=r['horizon']
    if P is None:P=total
    c=drift(n,1.,1.);scale=D/c['phase'];u,v,w=[x*scale for x in c['modal']]
    # Slopes and their ratios are independent of the launch mixture.
    out=2*u+c['beat']*scale
    def term(U,d,z):
        if P==0:return 0j
        f=P/total
        y=sum(cmath.exp(-1j*(d*P*a+(z-out)*(f*a)**3)) for a in ((j+.5)/steps-.5/P for j in range(steps)))
        return U*P*y/steps*cmath.exp(-1j*out*f**3)
    return term(S,ds,2*u),term(H,dh,-v-w)
@lru_cache(None)
def design(n,D):
    s,h=unit(n,D)
    ratio=abs(s/h)
    a=math.sqrt(D/drift(n,1.,ratio)['phase'])
    b=a*math.sqrt(ratio)
    z=(-s/h/ratio).conjugate()
    s0,h0=unit(n,0)
    z0=(-s0/h0/abs(s0/h0)).conjugate()
    return a,b,z,z0,s*a*a,h*b*b
if __name__=='__main__':
    for n in (32,48,60):
        for D in (-.2,-.75,-1.5):
            a,b,z,z0,s,h=design(n,D)
            print(n,D,a,b,abs(s),abs(s+h*z0.conjugate())/abs(2*s))
