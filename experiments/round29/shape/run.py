"""Resolve matched spectral dimensions with off-site linear response."""
from math import gamma,pi,cos,sin,sqrt,exp,erf,log,fsum,dist
from pathlib import Path
from random import Random
import json
N=65
k=gamma(.25)**4*(1+N*N)/(64*pi**3)
times=[4096,16384,65536]
def data(t,m):
    def compute(n,kind):
        if kind==3:
            width=1/sqrt((1+N*N)*t)
            end=.5*pi*sqrt(55/t)
            def a(q):return 4*t*(sin(q/2)**2+sin(q*N/2)**2)
        else:
            width=(k*t)**(-.25)
            end=pi/2*55**.25*width
            def a(q):return 16*t*k*sin(q/2)**4
        count=1+int(n*end/width)
        dq=end/count
        samples=[((i+.5)*dq,exp(-a((i+.5)*dq))) for i in range(count)]
        total=fsum(w for q,w in samples)
        def F(l):return fsum(w*cos(q*l) for q,w in samples)/total
        def C(u,v):return F(u+N*v) if kind==3 else F(u)*F(v)
        return ((total*dq/pi)**(kind-2),[C(*pt) for pt in sites])
    return [compute(m,j) for j in [3,4]]
radii=[1,4,8,16,32,64,128,192]
sites=[(r,0) for r in radii]+[(0,r) for r in radii]+( [(0,12),(0,48),(0,96),(65,-1),(32,-1),(32,1),(64,64)] )
exact=[]
for t in times:
    high=data(t,96);low=data(t,48)
    for (a,b),(c,d) in zip(high,low):
        assert abs(a/c-1)<1e-10 and dist(b,d)<1e-10
    exact.append(high)
def obs(truth,t,pts):return [exact[t][truth][1][sites.index(p)] for p in pts]
def likelihood(distance,sigma):return .5*(1+erf(distance/(2*sqrt(2)*sigma)))
def gap(pts):
    return dist([x for t in range(3) for x in obs(0,t,pts)],[x for t in range(3) for x in obs(1,t,pts)])
known=[]
for r in radii:
    d=gap([(r,0),(0,r)])
    known.append(dict(radius=r,distance=d,accuracy=[likelihood(d,s) for s in [.01,.03,.1]]))
print('known',known)
local=dist([0.]*3,[log(v[0][0]/v[1][0]) for v in exact])
print('local',local,likelihood(local,.01))
print('loop',gap([(65,-1)]),[obs(1,t,[(65,-1)])[0] for t in range(3)])
# Unknown width. Fit continuum families to exact-lattice synthetic correlations.
# Tabulate normalized fourth-order shape versus scaled position x.
def F4(x):
    q=[(j+.5)/32 for j in range(112)]
    return fsum(exp(-z**4)*cos(z*x) for z in q)/fsum(exp(-z**4) for z in q)
def prediction(branch,width,r,t):
    x=r/(width*(t/times[0])**(.5 if branch==0 else .25))
    return exp(-.25*x*x) if branch==0 else F4(x)
rng=Random(952734)
def run(R,both,sigma):
    # Fit along a single generator U with unknown effective scale.
    fit=[(0,R//2),(0,R),(0,3*R//2)]
    if both==2:fit +=fit[:]
    elif both:fit += [(1,R//2),(1,R),(1,3*R//2)]
    held=[(2,r) for r in [64,128,192]]
    grid=[]
    for typ in [0,1]:
        for j in range(141):
            width=16*16**(j/140)
            pred=[prediction(typ,width,r,times[t]) for t,r in fit+held]
            grid.append((typ,width,pred[:len(fit)],pred[len(fit):]))
    trials=1000
    summaries=[]
    for truth in [0,1]:
        means=[obs(truth,t,[(0,r)])[0] for t,r in fit+held]
        actual=means[len(fit):]
        count=[0,0];sse=[0.,0.,0.]
        for it in range(trials):
            z=[rng.gauss(x,sigma) for x in means[:len(fit)]]
            best=[min((dist(p,z),w,h) for a,w,p,h in grid if a==typ) for typ in [0,1]]
            pick=int(best[1][0]<best[0][0]);count[pick]+=1
            for idx,v in enumerate([0,1,pick]):
                sse[idx]+=dist(best[v][2],actual)**2
        summaries.append(dict(truth=truth+3,counts=count,rms=[sqrt(v/(trials*len(actual))) for v in sse]))
    print(R,both,sigma,sum(x['counts'][i] for i,x in enumerate(summaries))/(2*trials),summaries)
    return dict(R=R,both=both,sigma=sigma,details=summaries)
stats=[run(r,b,s) for r,b,s in [(8,True,.03),(32,True,.03),(64,True,.03),(128,False,.03),(128,True,.03),(128,True,.1),(128,2,.03)]]
Path(__file__).with_name('results.json').write_text(json.dumps(dict(sites=sites,times=times,exact=exact,local=local,known=known,stats=stats),indent=2)+'\n')
