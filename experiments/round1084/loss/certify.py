import sys
sys.path.insert(0,'../../round638/audit')
from chain import *
from collections import Counter
from contextlib import redirect_stdout
import io
def rows(n):
    p,K=build(n//125)
    levels=roots(p)
    w=certificate(n,levels,True)
    for j,h,r,R in [(1,f,10,Q(2,1000)),(2,g,16,Q(625,10**6))][:1+(n==625)]:
        z=levels[j]*8
        bins=Counter(map(tuple,proj(p,K,h).tolist()))
        a=sorted((sum(arb(str(v))*z**i for i,v in enumerate(k))/r,m) for k,m in bins.items())
        assert a[-1][0]==1 and a[-1][1]%2 and all(m%2==0 for _,m in a[:-1])
        gap=Q(6,1000) if j==1 else Q(19,10000)
        assert all(y-x>arb(str(gap)) for (x,_),(y,_) in zip(a,a[1:]))
        yield j,r,R,gap,w
def calc(n,j,w,bits,shift):
    gains=(Q(3,4),Q(5,4))
    with redirect_stdout(io.StringIO()):
        err=bootstrap(n,gains,gains,bits,True)
        E=budget(n,w,err,True,shift,Q(1,10))[j-1]
    return E
def test(n,r,R,gap,E):
    if E>R or 2*E>=gap:return 0
    # Complete odd bins. A residual hidden pair has a common value.
    if (n-3)*E>2*R:return 1
    # Two unknown pairs. Bound mean and half-difference separately.
    m=(n-5)*E/4
    # x^2+y^2 from half second moment; mean squares from quarter.
    # sum |a| over known native entries <= n/sqrt(r)
    sq=E*(2*Q(n,3)+(n-5)*E)/4+2*m
    return 5 if m<R and sq<=(R-m)**2 else 3
for n in (125,625):
    for j,r,R,gap,w in rows(n):
        print('band',n,j,'gap lower',float(gap),'radius',float(R))
        for shift in [Q(1,10**6),Q(0)]:
            for bits in (23,24,25,26,27,28,29,30,31,32,36,48):
                E=calc(n,j,w,bits,shift)
                print(n,j,float(shift),bits,float(E),float((n-3)*E/2),test(n,r,R,gap,E))
