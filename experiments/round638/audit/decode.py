"""Exact integer code path, assuming one unknown constant detector factor per site and
one common unknown multiplier on the six initial velocities. ADC order +1,+2,+3,−1,−2,−3."""
from chain import *
import numpy as np
def recover(adc,bits=24):
    assert adc.dtype.kind=='i'
    N=adc.shape[2];assert N in [125,625] and adc.shape==(2,3,N,81)
    assert adc.min()>=-2**(bits-1) and adc.max()<2**(bits-1)
    w=weights(N,True)
    diff=adc[0].astype(object)-adc[1].astype(object)
    # odd extrapolation times a common constant, 30*(3/2,-3/10,1/30)
    Y=45*diff[0]-9*diff[1]+diff[2]
    W=np.array(w,dtype=object)
    p=Y@W.T
    assert all(x>0 for x in p[:,0])
    result=[]
    for j in [1,2]:
        z=[Q(int(n),int(d)) for n,d in zip(p[:,j],p[:,0])]
        rank=round(max(z))
        print('site count, histogram, rank estimate, inferred rank',N,j,float(max(z)),rank)
        result.append(([a/rank for a in sorted(z)] if rank>0 else [],rank))
    return result
if __name__=='__main__':
    for nw in (1,5):
        N=125*nw
        a=np.load(f'../../round628/response/finite{N}.npz')['adc']
        V=recover(a)
        p,K=build(nw)
        lev=roots(p)
        for i,h in [(1,f),(2,g)]:
            vals,r=V[i-1]
            A=8*lev[i]
            truth=sorted(sum(arb(str(v))*A**j for j,v in enumerate(row))/r for row in proj(p,K,h).tolist())
            worst=max(abs(arb(str(x))-y).abs_upper() for x,y in zip(vals,truth))
            print('observed normalized discrepancy',float(worst))
            assert worst<arb('.0001') and r==(10 if i==1 else 14 if nw==1 else 16)
