"""Exact nonabelian finite graph checks plus scalar spectral checks. Standard library only."""
from fractions import Fraction as F
import itertools, json, math
from pathlib import Path


def graph_test(m=5, ticks=96):
    sites = list(itertools.product(range(m), repeat=3))
    index = {p:i for i,p in enumerate(sites)}
    links = [[index[(a%m,b%m,c%m)] for a,b,c in
              [(x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)]]
             for x,y,z in sites]
    def walk(v):
        return [(4*v[i]+sum(v[k] for k in nn))/8 for i,nn in enumerate(links)]
    def dot(v,w):
        return sum(x*y for x,y in zip(v,w))
    def add(v,w,a=1,b=1):
        return [a*x+b*y for x,y in zip(v,w)]
    def step(v,w):
        return add(walk(v),w,2,-1)
    def local(v,w):
        diff = add(v,w,1,-1)
        return dot(diff,diff)/2 + dot(w,add(v,walk(v),1,-1))
    def canonical(v,w):
        cv = walk(v)
        p = add(cv,w,1,-1)
        return (dot(p,p)+dot(v,v)-dot(cv,cv))/2
    def wronskian(v,w,a,b):
        return dot(w,a)-dot(v,b)
    def data(r):
        return [F(((i+1)**r+3*r*i)%19-9) for i in range(m**3)]
    v,w,a,b = [data(r) for r in range(1,5)]
    e0 = local(v,w)
    symp = wronskian(v,w,a,b)
    assert symp
    for _ in range(ticks):
        # K/2 = I-C at unit tick. Apply kick, drift and kick.
        p = add(walk(v),w,1,-1)
        half = add(p,add(v,walk(v),1,-1),1,-1)
        qnext = add(v,half)
        pnext = add(half,add(qnext,walk(qnext),1,-1),1,-1)
        v,w,a,b = step(v,w),v,step(a,b),a
        assert qnext == v and pnext == add(walk(v),w,1,-1)
        assert local(v,w)==canonical(v,w)==e0
        assert wronskian(v,w,a,b)==symp
    delta = [F(int(i==0)) for i in range(m**3)]
    u,prev,heat = delta,walk(delta),delta
    echoes = []
    for n in range(ticks+1):
        echoes.append(u[0])
        mixed = sum(math.comb(n,i)*echoes[abs(n-2*i)] for i in range(n+1))/2**n
        assert mixed==heat[0]
        heat = walk(heat)
        u,prev = step(u,prev),u
    return dict(modulus=m,sites=m**3,ticks=ticks,energy=str(e0),
                symplectic_pairing=str(symp),exact_return_identities=ticks+1,
                last_echo=float(echoes[-1]),exact_invariants=True,exact_split=True)


def scalar_test():
    # U is the one-step matrix and E is the unweighted invariant.
    def flow(theta, dt, scale, fraction):
        b = math.sin(theta)/dt
        phase = b*dt*scale*fraction
        if theta == 0:
            return (1.,dt*scale*fraction,0.,1.)
        return (math.cos(phase), math.sin(phase)/b,
                -b*math.sin(phase),math.cos(phase))
    def err(a,b):
        return max(abs(x-y) for x,y in zip(a,b))
    worst=0.
    alias_gap=0.
    local_gap=0.
    approximation=0.
    examples=[]
    for n in range(257):
        theta = n*math.pi/512
        c=math.cos(theta)
        s=math.sin(theta)
        r=theta/s if n else 1.
        approx=1.
        term=1.
        for j in range(1,25):
            term *= (2*j/(2*j+1))*(1-c)/2
            approx += term
        approximation=max(approximation,abs(r-approx))
        for dt in [0.25,1.,4.]:
            U=(c,dt,-s*s/dt,c)
            worst=max(worst,err(U,flow(theta,dt,r,1.)))
            local_gap=max(local_gap,err(U,flow(theta,dt,1.,1.)))
            if n:
                alias=(theta+2*math.pi)/s
                worst=max(worst,err(U,flow(theta,dt,alias,1.)))
                alias_gap=max(alias_gap,abs(flow(theta,dt,alias,0.5)[0]-
                                            flow(theta,dt,r,0.5)[0]))
            else:
                assert U==(1.,dt,0.,1.)
            if n in [0,128,256]:
                examples.append(dict(theta=theta,tick_duration=dt,frequency=theta/dt,
                                     generator_weight=r,local_tick_angle=s,
                                     energy_q1_p0=0.5*(s/dt)**2))
    assert worst < 2e-12 and alias_gap>1.9 and local_gap>0.5
    assert approximation<=2**-24
    return dict(angles=257,clocks=3,largest_exact_flow_error=worst,
                largest_wrong_flow_error=local_gap,largest_half_tick_diagonal_gap=alias_gap,
                degree24_max_error=approximation,examples=examples)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    out = dict(graph=graph_test(),spectral=scalar_test())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['graph'])
    print({k:v for k,v in out['spectral'].items() if k!='examples'})
