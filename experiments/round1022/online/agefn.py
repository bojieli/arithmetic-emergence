import numpy as np
from scipy.integrate import cumulative_trapezoid
def agefn(A,b,target,H,t):
    u,c=1/(1+b),1/(1+target)
    T=cumulative_trapezoid(u,A,initial=0)
    oracle=cumulative_trapezoid(c,A,initial=0)
    raw=A-A[0]
    # integral with true times is a diagnostic only
    supplied=cumulative_trapezoid(b,t,initial=0)
    estimated=raw-T
    err=np.stack([raw-t,T-t,oracle-t,supplied-H,estimated-H,raw-t-H])*1.e6
    late=(t>=2096)&(t<=2176)
    post=(t>=1850)&(t<=1930)
    active=(t>=200)&(t<=1600)
    assert late.any() and post.any() and active.any()
    return np.stack([err[:,late].mean(1),err[:,-1],np.mean(err[:,active]**2,axis=1)**.5,err[:,late].mean(1)-err[:,post].mean(1),np.max(abs(err),axis=1)])
