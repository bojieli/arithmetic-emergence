"""Conservative enclosures on a specified decimal period-four linear law."""
from decimal import Decimal as D, getcontext
from math import acos
from pathlib import Path
import json
getcontext().prec=60
A,B,K=map(D,['84.79318771573914','35.209983648649875','0.20890894205034952'])
C=12*(1+K)
f,g=[(x.ln()-4)/5 for x in (A,B)]
G=2/(2+f/25)
eps=D('1e-20')
def band(r):
    root=D(5).sqrt()
    diag=[D(2),(root-1)/2,(-root-1)/2,(-root-1)/2,(root-1)/2]
    x=[D(1)]*5
    def product(x):return [x[j-1]+x[(j+1)%5]+(4+diag[(j*r)%5])*x[j] for j in range(5)]
    for n in range(800):
        y=product(x)
        x=[t/y[0] for t in y]
    z=[K*(8-a/b) for a,b in zip(product(x),x)]
    return min(z)-eps,max(z)+eps
def cos40(x):
    assert 0<x<D('3.11')
    y=-x*x;z=s=D(1)
    for i in range(1,21):
        z*=y/((2*i)*(2*i-1));s+=z
    return s
def endpoint(t):
    a,b=2+(f-t)/25,2+(g-t)/25
    assert min(a,b)>D('1.42')
    X=1+((a*b)**2-(a+b)**2)/2
    N=G*(a*b*b-a-b)+(2-G)*(a*a*b-a-b)
    assert -1+eps<X<1-eps and N>eps
    s=(1-X*X).sqrt()
    z=D(acos(float(X)))
    low=z-D('1e-15');high=z+D('1e-15')
    # An initial floating-point guess need not be correctly rounded.
    while cos40(low)<X+eps:low-=D('1e-14')
    while cos40(high)>X-eps:high+=D('1e-14')
    return t,X,N,s,low,high
def interval(L,R):
    l,x,n,s,lo,_=L
    r,y,m,t,_,hi=R
    assert x>y and n>m
    smin=min(s,t)-eps
    smax=1 if x>=-eps and y<=eps else max(s,t)+eps
    return 2*l*(m-eps)/(25*hi*smax)-eps,2*r*(n+eps)/(25*lo*smin)+eps
def coverage(a,b,step):
    a,b,step=map(D,(a,b,step))
    lo=D(3);hi=D(0);left=endpoint(a);count=0
    while left[0]<b:
        right=endpoint(min(left[0]+step,b))
        x,y=interval(left,right)
        lo=min(lo,x);hi=max(hi,y);count+=1
        left=right
    return dict(low=str(lo),high=str(hi),count=count)
def main():
    spans=[band(r) for r in [1,2]]
    assert all(D('.21')<a<b<D('.30') for a,b in spans)
    assert C-D('.21')<D('14.3')
    tests=[('.21','.42','.00002'),('.42','1','.0002'),('1','10','.001'),('10','14.3','.0005')]
    bounds=[coverage(*t) for t in tests]
    pairs=[]
    for a,b in spans:
        row=[]
        for p,q in [(a,b),(C-b,C-a)]:
            # More than 1e−18 width avoids any doubt about monotonicity tests at equal rounded endpoints.
            row.append(list(map(str,interval(endpoint(p-D('1e-17')),endpoint(q+D('1e-17'))))))
        pairs.append(row)
    lo=min(D(o['low']) for o in bounds)
    hi=max(D(o['high']) for o in bounds)
    print('all',lo,hi,'low',bounds[0])
    print('pairs',[[list(map(float,x)) for x in z] for z in pairs])
    out=dict(bands=[[str(x),str(y)] for x,y in spans],tests=tests,bounds=bounds,pairs=pairs)
    Path('bounds.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
