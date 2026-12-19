"""Exact tensor-product bands of scaled space operator at fixed cell phase."""
import sys
sys.path.insert(0,'../../round942/front')
from sample import *
def canonical(x):
    return min(tuple(np.roll(x,i)) for i in range(len(x)))
def spectrum(col,t):
    a=[];v=[]
    for theta in t:
        l,_,s=calc(col,theta,True)
        a.append(l)
        v.append(s)
    return np.array(a),np.array(v)
def ratios(l,v):
    # Search all product triples via the zero of sum_i max_j l_ij(v_ij²-q)
    # which is strictly decreasing and piecewise linear. Also use direct enumeration.
    q=0
    for _ in range(1000):
        ids=np.argmax(l*(v*v-q),axis=1)
        d=l[np.arange(3),ids]
        u=v[np.arange(3),ids]
        best=d@(u*u)/d.sum()
        if abs(best-q)<1e-15:
            return np.sqrt(best),ids,u*np.sqrt(d/d.sum())
        q=best
    raise ArithmeticError
def sweep(mat,t,check):
    print('side',len(mat),'phase',list(t),'total bands',len(mat)**3*125)
    unique={}
    for r in mat.T:
        unique.setdefault(canonical(r),r)
    print('cyclic orbits',len(unique))
    winners=[(-1,)]*4
    slow=[]
    independent=0
    for k,r in enumerate(unique.values()):
        a,v=spectrum(r,t)
        w=a*v*v
        if check:
            lhs=np.sqrt(np.max((w[0,:,None,None]+w[1,None,:,None]+w[2,None,None,:])/(a[0,:,None,None]+a[1,None,:,None]+a[2,None,None,:])))
            independent=max(independent,abs(lhs-ratios(a,v)[0]))
        for j,lo in enumerate([0,1,5,25]):
            speed,inds,V=ratios(a[:,lo:],v[:,lo:])
            if speed>winners[j][0]:
                winners[j]=speed,k,inds+lo,V
        slow.append(np.sqrt(np.mean(v[:,-1]**2)))
    for rec in winners:print(*rec)
    if check:print('brute Δ',independent)
    print('RMS of 3 top independent slopes max',max(slow))
if __name__=='__main__':
    for t in [np.array([.1,.2,.3]),np.array([1.21,1.73,2.19]),np.array([2.95,3.05,3.11])]:
        sweep(tour,t,True)
