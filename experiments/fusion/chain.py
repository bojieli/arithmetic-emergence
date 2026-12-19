"""Exact edge allocations and independent angle-grid dynamic programming."""
import json,math
from pathlib import Path
def chain(r,d):
    return [math.comb(r,i)*math.comb(r,i+d) for i in range(max(0,-d),min(r,r-d)+1)]
def prove(m):
    A,B=sum(m[::2]),sum(m[1::2])
    edge=0
    for i,v in enumerate(m):
        edge=v*(A if i%2 else B)-edge
        assert edge>=0
    assert edge==0
    # Greedy integral maximum adjacent matching, independent of proportional flow
    residual=m[0];t=0
    for x in m[1:]:
        y=min(x,residual);residual=x-y;t+=y
    assert t==min(A,B)
    return A,B
def dp(m,n):
    # angles from 0 to pi/2, current input splits left and right
    x=[math.cos(math.pi*j/2/n) for j in range(n+1)]
    y=x[::-1];v=[0.]*(n+1)
    for a,b in zip(m,m[1:]):
        c=math.sqrt(a*b)
        v=[max(w+c*xi*yj for w,xi in zip(v,x)) for yj in y]
    return max(v)
def calc(r):
    den=4**r
    errors=[];matched=0;gap=0
    for d in range(-r,r+1):
        m=chain(r,d)
        a,b=prove(m);matched+=2*min(a,b)
        assert a+b==math.comb(2*r,r+d)
        assert abs(a-b)==(math.comb(r,(r+d)//2) if (r+d)%2==0 else 0)
        errors.append((a-b)**2/(2*den*(math.sqrt(a)+math.sqrt(b))**2))
        if r<=10:
            g=math.sqrt(a*b)-dp(m,160)
            assert g>=-1e-8
            gap+=g/den
    assert matched==den-2**r
    assert sum(math.comb(2*k,k)*math.comb(2*(r-k),r-k) for k in range(r+1))==den
    loss=math.fsum(errors);scale=4*math.comb(2*r,r)
    assert .9999999999<=loss*scale<=2.000000001
    if r<=10:assert gap<.000025
    return dict(r=r,loss=loss,ratio=loss*scale,grid_deficit=gap if r<=10 else None)
rows=[calc(r) for r in [*range(1,41),64,96,128]]
Path('chain.json').write_text(json.dumps(rows,indent=2)+'\n')
for x in rows[:10]:print(x)
