"""Test the shift/dilation family using null rays at fixed asymptotic impact."""
import math,json
from pathlib import Path

def index2(u,gamma):
    if gamma is None:
        return (1+u/2)**6/(1-u/2)**2
    c=(gamma-1)/2
    return math.exp(2*(gamma+1)*(math.log1p(c*u)/c if c else u))

def angle(m,gamma,n):
    def acc(x):
        u=m*x
        d=(1+gamma)/(1+(gamma-1)*u/2) if gamma is not None else 1.5/(1+u/2)+.5/(1-u/2)
        return -x+m*d*index2(u,gamma)
    def step(x,v,h):
        a=acc(x); b=acc(x+h*v/2); d=acc(x+h*v/2+h*h*a/4)
        e=acc(x+h*v+h*h*b/2)
        return x+h*v+h*h*(a+b+d)/6,v+h*(a+2*b+2*d+e)/6
    x,v,h=0.,1.,math.pi/n
    for i in range(2*n):
        y,w=step(x,v,h)
        if y<0:
            l,r=0.,h
            for _ in range(48):
                t=(l+r)/2
                if step(x,v,t)[0]>0:l=t
                else:r=t
            return i*h+t-math.pi,abs(step(x,v,t)[1]+1)
        x,v=y,w
    raise ValueError
def match(m):
    goal=angle(m,None,1024)[0]
    l,r=.5,1.1
    for _ in range(42):
        g=(l+r)/2
        if angle(m,g,1024)[0]<goal:l=g
        else:r=g
    return g
def coefficients(g,m,n):
    zero=angle(0,g,n)[0]
    p,q=[angle(t,g,n)[0]-zero for t in (m,-m)]
    return (p-q)/(2*m),(p+q)/(2*m*m)
def fitted(g,n):
    return [(4*a-b)/3 for a,b in zip(coefficients(g,.0005,n),coefficients(g,.001,n))]
rows=[]
for g in (-1,0,.5,1,1.5,None):
    expected=[4,15*math.pi/4] if g is None else [2*(1+g),math.pi*(1+g)*(2*(1+g)-(g-1)/2)/2]
    a,b=fitted(g,1024),fitted(g,2048)
    assert max(abs(x-y) for x,y in zip(b,expected))<2e-6
    rows.append(dict(gamma=g,exact=expected,coarse=a,fine=b))
cal=[]
for m in (.001,.01,.03):
    g=match(m)
    test=[]
    for t in (.0001,.001,.01,.03):
        ref=angle(t,None,2048)[0]
        fit,drift=angle(t,g,2048)
        assert drift<1e-10
        if t==m: assert abs(fit-ref)<1e-10
        test.append(dict(m=t,reference=ref,angle=fit,fractional=fit/ref-1))
    cal.append(dict(m=m,gamma=g,tests=test))
Path('results.json').write_text(json.dumps(dict(coefficients=rows,calibration=cal),indent=2)+'\n')
for r in cal:print(r['m'],r['gamma'],[round(t['fractional'],8) for t in r['tests']])
