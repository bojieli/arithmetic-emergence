from flow import *
from scipy.special import roots_legendre
y,w=roots_legendre(28)
y=(y+1)/2;w=w/2
a,b=np.meshgrid(y,y)
s=np.stack([a,(1-a)*b,(1-a)*(1-b)],axis=-1)
weight=2*(1-a)*np.outer(w,w)
def simplex(c,t):
    out=np.zeros((3,2))
    for i,j,k,l in product(range(3),repeat=4):
        if not t[i,j,k,l]:continue
        z=c[[j,k,l]]
        zeta=np.sqrt(s@(z*z))
        out[i]+=t[i,j,k,l]/np.prod(z)*np.array([np.sum(weight/zeta**3),np.sum(weight/zeta)])
    return out*loop**2/6
rng=np.random.default_rng(495)
err=[]
for rep in range(60):
    c=rng.uniform(.65,1.5,3)
    W=rng.uniform(0,1,(3,)*4)
    d=simplex(c,W)
    e=response(c,W,n=32)
    err.append(np.max(abs(d/e-1)))
print('max fractional difference',max(err))
assert max(err)<1.e-10
T=weights()
for g in [.1,1.,2.]:
    # strictly positive quartic matrix shift to remove flat ray at tree level
    # M -> M + dI. independent sign symmetry of primitive, rev projection afterward
    for d in [0.,.1,.5]:
        # S= [2(.75+d)+d]N
        B=5*(1.50+3*d)*g*loop*1.1**3/(12*.9**6)
        print('g d exponent budget, min surviving fraction',g,d,B,np.exp(-B))
