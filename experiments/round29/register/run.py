"""Passive transport of two reversible multiplication stages."""
from math import pi,cos,sin,sqrt,comb
import cmath,random,json,itertools
from pathlib import Path

def gate(p,t,u,read=True):
    a,b,c,x,y,w,z=u
    block,k=divmod(t,p-1);stage,r=divmod(block,4)
    if r%2==0:
        count=a if not stage else (w if read else 0)
        if k<count:x=(x+(1 if r==0 else -1))%p
    elif k<(b if not stage else c):
        sign=1 if r==1 else -1
        y=(y+sign)%p
        if stage:z=(z+sign*x)%p
        else:w=(w+sign*x)%p
    return a,b,c,x,y,w,z
def table(p,read):
    d=8*(p-1);m=0
    for a,b,c in itertools.product(range(p),repeat=3):
        u=a,b,c,0,0,0,0
        for t in range(d):
            u=gate(p,t,u,read)
            if t+1==d//2:assert u==(a,b,c,0,0,a*b%p,0)
        m+=u==(a,b,c,0,0,a*b%p,a*b*c%p)
    return m
def evolve(edges,steps,tmax,beta=0):
    n=len(edges)+1
    u=[0j]*n;u[0]=1.
    dt=tmax/steps
    def f(x):
        y=[0j]*n
        for i,w in enumerate(edges):
            y[i]-=1j*w*(x[i+1]-beta*x[i])
            y[i+1]-=1j*w*(x[i]-beta*x[i+1])
        return y
    def move(v,z,h):return [a+b*h for a,b in zip(v,z)]
    for j in range(steps):
        a=f(u);b=f(move(u,a,dt/2));c=f(move(u,b,dt/2));d=f(move(u,c,dt))
        u=[v+dt*(q+2*r+2*s+t)/6 for v,q,r,s,t in zip(u,a,b,c,d)]
    return u
def full():
    # Evolve a coherent superposition under the explicitly wired Hamiltonian.
    p=3;d=16
    states=list(itertools.product(range(p),repeat=7))
    for t in range(d):assert len({gate(p,t,u) for u in states})==len(states)
    target={};x={}
    for a,b,c in itertools.product(range(p),repeat=3):
        amp=cmath.exp(1j*(a+3*b+9*c))/sqrt(27)
        x[0,(a,b,c,0,0,0,0)]=amp
        target[d,(a,b,c,0,0,a*b%p,a*b*c%p)]=amp
    # degree-16 polynomial in H via short Taylor steps, construct inverse gates independently
    back=[{gate(p,t,s):s for s in states} for t in range(d)]
    for step in range(24):
        v=x.copy()
        for order in range(1,17):
            y={}
            for (t,s),z in v.items():
                for j,r in ((t+1,gate(p,t,s) if t<d else None),(t-1,back[t-1][s] if t else None)):
                    if r is None:continue
                    k=max(j,t);key=(j,r)
                    y[key]=y.get(key,0)-1j*pi/48/order*sqrt(k*(d+1-k))*z
            for key,z in y.items():x[key]=x.get(key,0)+z
            v=y
    err=sqrt(sum(abs(z-target.get(k,0))**2 for k,z in x.items()))
    assert err<1e-10
    return err
rng=random.Random(15039);rows=[]
for p in (3,5,8,12):
    d=8*(p-1);J=[sqrt((i+1)*(d-i))/d for i in range(d)]
    t=pi*d/2
    probs=[]
    for beta in (0,1):
        u=evolve(J,16*d,t,beta)
        probs.append(abs(u[-1])**2)
    pert=[]
    for sd in (.01,.05):
        runs=[]
        for i in range(20):
            v=evolve([w*(1+sd*rng.gauss(0,1)) for w in J],10*d,t)
            runs.append(abs(v[-1])**2)
        pert.append(sum(runs)/len(runs))
    rows.append(dict(p=p,d=d,hits=table(p,True),disabled=table(p,False),transfer=probs,disorder=pert,late=cos(.05*pi/2)**(2*d)))
    assert rows[-1]['hits']==p**3 and probs[0]>.99999
    print(rows[-1],flush=True)
Path('results.json').write_text(json.dumps(dict(rows=rows,coherent_error=full()),indent=2)+'\n')
