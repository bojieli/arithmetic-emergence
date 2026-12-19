"""Dyadic interval certification of the asymptotic product-threshold constant."""
from certify import S,B,add,divide,times,neg,enclosure,F
from pathlib import Path
import math,json
if not __debug__:raise RuntimeError("Use assertions")
def test(r,boundary,target):
    # Half-bandwidth n is preserved under leading symmetric elimination.
    n=2*r
    N=n*n
    t=enclosure(target,target)
    A=[[(0,0)]*(n+1) for i in range(N)]
    w=[F(-1,2*i-n+1) for i in range(n)]
    for i in range(N):
        x,y=divmod(i,n)
        h,v=w[y],w[x]
        d=(abs(h) if x in (0,n-1) else 0)+(abs(v) if y in (0,n-1) else 0)
        A[i][0]=add(t,enclosure(-d,-d)) if boundary else t
        if x+1<n:A[i][n]=enclosure(-h,-h)
        if y+1<n:A[i][1]=enclosure(-v,-v)
    piv=[]
    for k in range(N):
        p=A[k][0];piv.append(p)
        assert p[0]>0 or p[1]<0
        if p[1]<0:break
        m=min(n,N-k-1)
        for i in range(1,m+1):
            factor=divide(A[k][i],p)
            for j in range(i,m+1):
                A[k+i][j-i]=add(A[k+i][j-i],neg(times(factor,A[k][j])))
    return dict(r=r,target=str(target),boundary=boundary,positive=p[0]>0,pivots=piv)
def main():
    r=12
    lo,hi=F('2.78047778'),F('2.78047780')
    assert hi>2+F(2,2*r+1)
    x=test(r,False,lo);y=test(r,True,hi)
    print(x['positive'],len(x['pivots']),y['positive'],len(y['pivots']))
    assert not x['positive'] and y['positive'] and len(y['pivots'])==4*r*r
    out=dict(bits=B,lower=x,upper=y)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    for a in (lo,hi):
        print('correction',math.log(2*float(a)/math.pi))
if __name__=='__main__':main()
