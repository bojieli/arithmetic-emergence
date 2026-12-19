import math,collections,json
from pathlib import Path
def adjacent(q,p):
    x,y,w,z=q
    return [(x+1,y,w,z),(x-1,y,w,z),(x,y+1,w,(z+x)%p),(x,y-1,w,(z-x)%p),(x,y,w+1,z),(x,y,w-1,z)]
def check(p,A):
    # dt/h=1/4, h=1. Background is a spatially homogeneous rotating solution.
    r=1/16
    theta=2*math.asin(math.sqrt((1-math.log(A*A))*r)/2)
    origin=(0,0,0,0)
    prev={};now={origin:1+0j};counts={origin:1};seen=set(counts)
    samples=[]
    for t in range(10):
        new=collections.defaultdict(complex)
        nextcounts=collections.Counter()
        for x,num in counts.items():
            for y in adjacent(x,p):
                if y not in seen:nextcounts[y]+=num
        e=complex(math.cos(t*theta),math.sin(t*theta))
        for x,u in now.items():
            df=(1-math.log(A*A))*u-2*e*(e.conjugate()*u).real
            new[x]+=(2-6*r)*u-prev.get(x,0)-r*df
            for y in adjacent(x,p):new[y]+=r*u
        seen.update(nextcounts)
        assert set(new)==seen
        assert all(new[y]==n*r**(t+1) for y,n in nextcounts.items())
        samples.append([len(nextcounts),len(seen),abs(new[origin])])
        counts=nextcounts;prev,now=now,new
    return dict(p=p,A=A,samples=samples)
def growth(w,K):
    B=2*K-2+4*w*w; s=2*K*(K-2)/(B+math.sqrt(B*B-4*K*(K-2)))
    rate=math.sqrt(-s)
    # Independently evolve the continuum-time linearization, seeded on the growing eigenvector
    v=-2*w*rate/(K+rate**2)
    y=(1,v,rate,rate*v)
    def f(y):
        a,b,c,d=y
        return (c,d,2*w*d-(K-2)*a,-2*w*c-K*b)
    dt=.005
    def step(y,k,t):return tuple(a+t*b for a,b in zip(y,k))
    for _ in range(2000):
        a=f(y);b=f(step(y,a,dt/2));c=f(step(y,b,dt/2));d=f(step(y,c,dt))
        y=step(y,[(i+2*j+2*k+l)/6 for i,j,k,l in zip(a,b,c,d)],dt)
    assert abs(math.log(y[0])/10-rate)<1e-10
    return dict(w=w,K=K,rate=rate,amplification=y[0])
runs=[check(p,A) for p in (5,8,12) for A in (.1,.5,1)]
g=[growth(w,K) for w in (1,2,3) for K in (.25,1,1.75)]
print(sum(sum(t[0] for t in r['samples']) for r in runs),[x['samples'][-1] for x in runs[:3]],g[4])
Path('results.json').write_text(json.dumps(dict(front=runs,growth=g),indent=2)+'\n')
