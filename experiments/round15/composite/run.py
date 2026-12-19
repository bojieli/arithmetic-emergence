from pathlib import Path
import json,math as m,random,cmath
def clock(h,r,beta,d):
    p=round(12/h**2)
    mass=2*m.sin(m.pi*r/p)/h**2
    v=[beta*a/m.hypot(*d) for a in d]
    # lowest root of concave function of squared frequency
    def residual(t):
        return t-mass**2-sum(2*t*a*a/(1+m.sqrt(max(0,1-h*h*t*a*a))) for a in v)
    def slope(t):
        return 1-sum(a*a/m.sqrt(max(1e-30,1-h*h*t*a*a)) for a in v)
    lo=0;hi=1/(h*max(map(abs,v)))**2
    for _ in range(70):
        t=.5*(lo+hi)
        if slope(t)>0:lo=t
        else:hi=t
    if residual(t)<0:return None
    hi=t;lo=0
    for _ in range(70):
        t=(lo+hi)/2
        if residual(t)>0:hi=t
        else:lo=t
    w=m.sqrt(t)
    k=[m.asin(h*w*a)/h for a in v]
    def freq(k):return m.sqrt(mass**2+sum((2*m.sin(q*h/2)/h)**2 for q in k))
    assert abs(freq(k)-w)<1e-10
    for j in range(3):
        dk=1e-5
        vel=(freq([q+dk*(i==j) for i,q in enumerate(k)])-freq([q-dk*(i==j) for i,q in enumerate(k)]))/(2*dk)
        assert abs(vel-v[j])<1e-8
    rate=(w-sum(x*y for x,y in zip(k,v)))/mass
    return rate
rng=random.Random(915)
directions=[[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,1,1]]+[[rng.gauss(0,1) for j in range(3)] for i in range(27)]
rows=[]
for h in (1,.5,.25,.125,.0625,.03125,.015625,.0078125):
    for beta in (.3,.6,.8):
        data=[[clock(h,r,beta,d) for d in directions] for r in range(1,7)]
        valid=[v for x in data for v in x if v is not None]
        err=max([abs(x-m.sqrt(1-beta**2)) for x in valid],default=None)
        rows.append(dict(h=h,beta=beta,available=len(valid),error=err,rates=data))
        if beta==.8:print(h,len(valid),err)
# Check eigenvalue by explicitly executing links on pairs, including winding
errors=[]
for h in [1,.5,.25,.125]:
 p=round(12/h**2)
 for _ in range(100):
    x,y,w,z1,z2=[rng.randrange(-p,p) for _ in range(5)]
    k=[rng.uniform(-1,1) for _ in range(3)];r=rng.randint(1,6)
    def wave(x,y,w,a,b):
        return cmath.exp(1j*(h*(x*k[0]+y*k[1]+w*k[2])+m.tau*(r*(a-b)%p)/p))
    f=wave(x,y,w,z1,z2);L=0
    for j in (-1,1):
        L+=(3*f-wave(x+j,y,w,z1,z2)-wave(x,y+j,w,z1+j*x,z2+j*x)-wave(x,y,w+j,z1,z2))/h**2
        L+=(f-wave(x,y,w,z1+j,z2))/h**4
    expected=sum((2*m.sin(t*h/2)/h)**2 for t in k)+(2*m.sin(m.pi*r/p)/h**2)**2
    errors.append(abs(L-expected*f))
assert max(errors)<1e-8
Path("results.json").write_text(json.dumps(dict(directions=directions,rows=rows,stencil=max(errors)),indent=2)+'\n')
