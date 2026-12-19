import math as m,json
from pathlib import Path
B=m.pi/6
def f(x,N,e):
    # dimensionless K/B. Value, first derivative, second derivative
    a,b,c=1.,0.,0.
    for j in [0]+list(range(1,N+1)):
        r,s=(x,1) if j==0 else (1-x/j,-1/j)
        a,b,c=a*r,b*r+a*s,c*r+2*b*s
    return x+e*a*a,1+2*e*a*b,2*e*(b*b+a*c)
def speed(k,j,n,e):
    y,d,s=f(j+k*k,n,e)
    return k*d/m.sqrt(y)
def clock(j,n,e,v):
    w0=m.sqrt(f(j,n,e)[0])
    lo=0
    for step in range(1,20001):
        hi=step/2000
        if speed(hi,j,n,e)>=v:break
        lo=hi
    assert hi<10
    for _ in range(65):
        k=(lo+hi)/2
        if speed(k,j,n,e)>v:hi=k
        else:lo=k
    y,d,_=f(j+k*k,n,e)
    w=m.sqrt(y)
    def omega(x):return m.sqrt(f(j+x*x,n,e)[0])
    fd=(omega(k+.000001)-omega(k-.000001))/.000002
    assert abs(fd-v)<1e-6,(fd,v)
    return dict(mode=j,v=v,k=k*m.sqrt(B),rate=(w-v*k)/w0,reference=m.sqrt(1-v*v),rest=w0*m.sqrt(B),slow_fraction=1/f(j,n,e)[1])
rows=[]
for n,e in [(0,0),(0,.1),(1,.1),(3,.1),(6,.1)]:
    data=[clock(j,n,e,v) for j in range(1,7) for v in [.01,.3,.6]]
    rows.append(dict(N=n,eta=e,clocks=data))
    print(n,e,[(c['mode'],round(c['rate'],6),round(c['slow_fraction'],5)) for c in data if c['v']==.6])
    for j in range(n+1):
        assert f(j,n,e)[:2]==(j,1)
    assert f(0,n,e)[1]==1
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
