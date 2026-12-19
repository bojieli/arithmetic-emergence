"""Finite quotient diagnostics, exact local excursion and period-six test."""
import itertools, json, math
from fractions import Fraction as F
from pathlib import Path


def graph(m):
    sites=list(itertools.product(range(m),repeat=3))
    ix={p:i for i,p in enumerate(sites)}
    return [[ix[(a%m,b%m,c%m)] for a,b,c in
             [(x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)]]
            for x,y,z in sites]


def switch(x):
    r=abs(x)
    if r<=.32: return 0.
    if r>=.42: return 1.
    s=10*(r-.32)
    return s*s*(3-2*s)


def adjacency(q,links):
    return [q[a]+q[b]+q[c]+q[d] for a,b,c,d in links]


def profile(links):
    b=[float(i in links[0]) for i in range(len(links))]
    v=[0.]*len(b)
    for _ in range(64):
        v=[-(x+y)/8 for x,y in zip(b,adjacency(v,links))]
        v[0]=0.
    value=8+sum(v[i] for i in links[0])
    v[0]=1.
    return v,value


def drift(links,v,V,ticks=128):
    def force(q):
        return [x+(a-V*switch(x)*x)/4 for x,a in zip(q,adjacency(q,links))]
    def energy(x,y):
        return sum(.5*(a-b)**2+b*(4*a-c)/8 for a,b,c in
                   zip(x,y,adjacency(x,links)))+V*x[0]*y[0]/8
    x=v[:]
    y=[u/2 for u in force(x)]
    start=energy(x,y)
    residual=0.
    error=0.
    trace=[]
    for t in range(1,ticks+1):
        z=[a-b for a,b in zip(force(y),x)]
        d=V/8*sum(((i==0)-switch(w))*w*(c-a) for i,(a,w,c) in enumerate(zip(x,y,z)))
        residual+=d
        actual=energy(y,z)-start
        error=max(error,abs(actual-residual))
        trace.append(dict(t=t,center=y[0],gate=switch(y[0]),delta=d,drift=actual))
        x,y=y,z
    assert error<1e-10
    return dict(initial=start,first_gate_exit=next((v['t'] for v in trace if v['gate']!=1),None),
                accumulated=actual,max_absolute=max(abs(v['drift']) for v in trace),
                identity_error=error, trace=trace)


def excursion(V):
    links=graph(7)
    x=[F(0)]*len(links)
    y=x[:]
    x[0]=F('-0.14')
    y[0]=F('0.43')
    for i in links[0]:
        x[i]=F('0.3')
        y[i]=F('0.30')
    prev=[a+b/4-c for a,b,c in zip(x,adjacency(x,links),y)]
    z=[a+(b-(V*a if i==0 else 0))/4-c
       for i,(a,b,c) in enumerate(zip(y,adjacency(y,links),x))]
    nxt=[a+b/4-c for a,b,c in zip(z,adjacency(z,links),y)]
    def energy(v,w):
        return sum((a-b)**2/2+b*(4*a-c)/8 for a,b,c in zip(v,w,adjacency(v,links)))
    initial=energy(prev,x)
    final=energy(z,nxt)
    assert final-initial==V*y[0]*(x[0]-z[0])/8
    maxima=[max(map(abs,v)) for v in (prev,x,y,z,nxt)]
    assert max(maxima[:2]+maxima[3:])<F('0.32') and final<initial
    return dict(V=str(V),maxima=list(map(float,maxima)),before=float(initial),after=float(final),
                difference=str(final-initial))


def tangent(links,V):
    # Interpolate the transition using rational data and slopes.
    def vec(k): return [F((i*i+k*i+3*k)%113-56,100) for i in range(len(links))]
    q=vec(7)
    def derivative(a):
        s=min(F(1),max(F(0),10*(abs(a)-F('0.32'))))
        return s*s*(3-2*s)+abs(a)*60*s*(1-s)
    def push(x,y):
        return y,[w+(a-V*derivative(u)*w)/4-v
                  for u,v,w,a in zip(q,x,y,adjacency(y,links))]
    def pair(z,w):
        return sum(a*d-b*c for a,b,c,d in zip(*z,*w))
    z,w=(vec(1),vec(3)),(vec(2),vec(6))
    before=pair(z,w)
    assert before and before==pair(push(*z),push(*w))
    return dict(wronskian=str(before),checked=True)

def orbit(V):
    lo=.32
    hi=.42
    for _ in range(60):
        a=(lo+hi)/2
        if switch(a)*V<4:lo=a
        else:hi=a
    s=10*(a-.32)
    d0=1-V*a*60*s*(1-s)/4
    q=[a,a,0.,-a,-a,0.]
    err=max(abs(q[(i+1)%6]+q[i-1]-(2-V*switch(t)/4)*t) for i,t in enumerate(q))
    assert d0<-1 and err<1e-12
    return dict(amplitude=a,orbit_error=err,d0=d0,minimum_half_trace_bound=-2*d0)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    links=graph(7)
    v,V=profile(links)
    r=dict(modulus=7,sites=len(v),V=V,tangent=tangent(links,F("7.4740218984")),excursion=[excursion(x) for x in (F(7),F("7.4740218984"),F(8))],orbit=orbit(V))
    for key,value in [('tuned',V),('detuned',V-.02)]:
        t=r[key]=drift(links,v,value)
        assert (t['first_gate_exit'] is None and t['max_absolute']<1e-12) if key=='tuned' else t['first_gate_exit']==34
        print(key,{k:v for k,v in t.items() if k!='trace'})
    print(r['excursion'],r['orbit'])
    Path('results.json').write_text(json.dumps(r,indent=2)+'\n')
