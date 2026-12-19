from chain import *
from exact import first
from itertools import product,combinations_with_replacement
from collections import Counter
from math import prod,isqrt
import numpy as np
S=10**7
def num(x):
    a=round(float(x)*S)
    assert abs(x*S-a)<1
    return a
def grid(row,a):
    return Counter(num(sum(arb(str(v))*a**j for j,v in enumerate(r))) for r in row.tolist())
def orb(A,m,tol):
    return {(i,j) for i,j in product(A,repeat=2) if max(min(abs(num(h)-l) for l in A) for h in
        [c*(arb(j-m)/S)-arb(i-m)/S+arb(m)/S,
         -c*(arb(i+j-2*m)/S)+arb(m)/S,
         c*(arb(i-m)/S)-arb(j-m)/S+arb(m)/S])<=tol}
def residual(A,m):
    # integer scaled recurrence with |error| < 100 scale units
    cc=num(c)
    def d(i,j):
        return max(min(abs(l-u) for l in A) for u in
                     [cc*(j-m)//S-i+2*m,-cc*(i+j-2*m)//S+m,cc*(i-m)//S-j+2*m])
    return min(d(i,j) for i,j in product(A,repeat=2))
def second(A):
    assert len(A)==48 and sum(v for k,v in A.items() if k>14*S)==3
    L=[num(2*(2*arb.pi()*k/25).cos()) for k in range(25)]
    def dist(n):return min(abs(n-j) for j in A)
    cases=set()
    for a in range(9):
        for b in range(9-a):
            if max(dist((16-2*(a+b))*S+a*L[i]+b*L[j]) for i,j in [(5,10),(10,5)])<=100020:
                cases.add(a+b)
    assert cases=={0,1,5,6}
    gap5=residual([x for x in A if x<14*S],6*S)
    y=L[1::5]
    gap1=min(max(dist(x-y[0]+z) for z in y) for x in A)
    gap6=min(max(residual(A,m+n+z) for z in y) for m,n in combinations_with_replacement([L[0],L[5],L[10]],2))
    print('second histogram gaps',gap1/S,gap5/S,gap6/S)
    assert min(gap5,gap6)>263000 and gap1>801000
def abelian(A):
    U=[num((2*arb.pi()*k/25).cos()) for k in range(25)]
    def dist(n):return min(abs(n-5*k) for k in A)
    possible=[]
    for a in range(6):
        for b in range(6-a):
            if max(dist((5-a-b)*S+a*U[i]+b*U[j]) for i,j in [(5,10),(10,5)])<=100020:
                possible.append((a,b))
    assert set(possible)=={(0,0),(0,5),(5,0)}
    gap=min(max(dist(sum(U[(k+t)%25] for k in line)) for t in range(0,25,5)) for line in combinations_with_replacement(range(1,25,5),5))
    print('cyclic gap',gap/(5*S))
    assert gap>100020
def order25(rads,counts):
    # precompute all rounded DFT summands by intervals
    q=np.array([[[num(d*(2*arb.pi()*k/5).cos()/5),num(d*(2*arb.pi()*k/5).sin()/5)] for k in range(5)] for d in rads],dtype=np.int64)
    # common transform tolerance .00212
    T=21200
    # all four independent phases enumerated per assignment
    ph=np.array([[0,*p] for p in product(range(5),repeat=4)])
    ix=np.arange(5)
    mats=(ph[:,:,None]-np.outer(ix,ix))%5
    lines=np.array(list(product(range(5),repeat=5)))
    hist=np.stack([np.sum(lines==i,axis=1) for i in ix],axis=1)
    ds=np.array([num(y) for y in rads])
    tests=passed=0
    for i,j,t in product(ix,repeat=3):
        p=S//5+2*q[i,ix,0]+2*q[j,(2*ix-t)%5,0]
        if p.min()<-T:continue
        avail=np.array(counts)
        avail[i]-=1;avail[j]-=1
        # looser 25T Parseval cutoff
        packed=(hist<=avail).all(axis=1)&(abs(hist@(ds**2)-5*p@np.roll(p,1))<=25*T*S)
        if not np.any(packed):continue
        limits=[]
        for h,k in zip(p,np.roll(p,-1)):
            low=max(isqrt(max(0,h-T)*max(0,k-T))-T,0)
            high=isqrt((h+T)*(k+T))+T+1
            limits.append((low**2,high**2))
        lo,hi=np.array(limits).T
        for line in lines[packed]:
            R=q[line[None,:,None],mats].sum(axis=1)
            sq=(R**2).sum(axis=2)
            tests+=len(R)
            for h in R[((lo<=sq)&(sq<=hi)).all(axis=1)]:
                passed+=1
                # certify the product cannot rotate by 72 degrees
                x,y=1,0
                for u,v in h:
                    u,v=int(u),int(v)
                    assert u*u+v*v>=(120000)**2
                    x,y=x*u-y*v,y*u+x*v
                assert x>100*abs(y)
    print('phase trials and survivors',tests,passed)
    assert passed==30
if __name__=='__main__':
    c=(arb(5).sqrt()-1)/2
    p,K=build(1)
    alpha=8*roots(p)[1]
    row=proj(p,K,f)
    A=grid(row/10,alpha)
    z,n,c0=first(row)
    d=[sum(arb(str(x))*alpha**j for j,x in enumerate(y)) for y in z]
    assert len(A)==18 and A[S]==1 and max(x for x in A if x!=S)<7430000
    assert sum(v for k,v in A.items() if abs(k)<1000000)==36
    assert min(abs(x-y) for x,y in product(A,repeat=2) if x!=y)>60000
    pairs=set()
    for u in [arb(1)]+d:
        vals=[num(u*(2*arb.pi()*k/5).cos()) for k in range(5)]
        assert set(vals)<=A.keys()
        pairs.update(zip(vals,vals[1:]+vals[:1]))
    assert len(pairs)==30 and orb(A,0,52500)==pairs
    abelian(A)
    order25(d,n)
    p,K=build(5)
    second(grid(proj(p,K,g),8*roots(p)[2]))
