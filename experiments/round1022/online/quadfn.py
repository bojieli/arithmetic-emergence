import numpy as np
from scipy.integrate import cumulative_trapezoid
def agefn(A,b,target,H,t):
    u,c=1/(1+b),1/(1+target)
    T=integrate(u,A)
    oracle=integrate(c,A)
    raw=A-A[0]
    # integral with true times is a diagnostic only
    supplied=integrate(b,t)
    estimated=raw-T
    err=np.stack([raw-t,T-t,oracle-t,supplied-H,estimated-H,raw-t-H])*1.e6
    late=(t>=2096)&(t<=2176)
    post=(t>=1850)&(t<=1930)
    active=(t>=200)&(t<=1600)
    assert late.any() and post.any() and active.any()
    return np.stack([err[:,late].mean(1),err[:,-1],np.mean(err[:,active]**2,axis=1)**.5,err[:,late].mean(1)-err[:,post].mean(1),np.max(abs(err),axis=1)])

def integrate(y,x):
    # degree 4 one-sided interval integral. subtract left value before applying
    # weights to preserve the constant input exactly. first three gaps are trapezoids.
    h=np.diff(x)
    val=h*(y[1:]+y[:-1])*.5
    j=np.arange(4,len(x))[:,None]-np.arange(5)
    u=(x[j]-x[j[:,1:2]])/h[3:,None]
    a,w=np.polynomial.legendre.leggauss(3)
    b=u[:,:,None]-u[:,None,:]
    r=np.arange(5)
    b[:,r,r]=1
    s=0
    for g,l in zip((1+a)/2,w/2):
        t=(g-u)[:,None,:]/b
        t[:,r,r]=1
        s+=l*t.prod(2)
    dy=y[j]-y[j[:,1:2]]
    val[3:]=h[3:]*(y[3:-1]+(s*dy).sum(1))
    return np.r_[0,val.cumsum()]
