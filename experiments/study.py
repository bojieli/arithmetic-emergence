"""Python 3.10+. Rebuild the evidence. No third party libraries.
Numeric indices are used by fixtures and oracles, never by recover().
"""
import json, random, math, cmath, statistics, itertools, pathlib, sys
from math import sin, pi, tau
if not __debug__: raise RuntimeError('run without -O')
def setspace():
    # Little-endian tape. Each tick changes local bits or appends a blank.
    bits=[0]; last=None; jumps={}; stalls=[]; log=[]
    for phase in range(65553):
        n=int(''.join(map(str,bits[::-1])),2)
        d=len(bits)
        assert phase==n+d-1 and 2**(d-1)-1<=n<=2**d-1
        if phase<13: log.append([phase,n,d])
        if last is not None:
            jumps.setdefault(last,set()).add(n)
            assert n-last in (0,1)
            if n==last: stalls.append(n)
        last=n
        if all(bits): bits.append(0)
        else:
            for j,b in enumerate(bits):
                bits[j]=1-b
                if not b:break
    bad=[x for x,r in jumps.items() if len(r)>1]
    assert bad==stalls==[2**d-1 for d in range(1,17)]
    assert all(r-{x}=={x+1} for x,r in jumps.items())
    return dict(observations=phase+1,last=n,trace=log,ambiguous_numbers=bad)

def recover(s,z):
    """s is a dictionary on opaque labels, z is a distinguished vertex.
    Reconstruct translations and additive endomorphisms using edges only.
    A partial ray ends with None. A cycle closes at z.
    """
    def walk(first,step):
        f={}; x=z; y=first
        while x is not None and x not in f:
            f[x]=y
            x=s[x]
            if x is not None: y=step.get(y)
        if x is not None: assert f[x]==y
        assert len(f)==len(s)
        return f
    plus={a:walk(a,s) for a in s}
    times={a:walk(z,plus[a]) for a in s}
    return plus,times

def graph_test():
    rng=random.Random(137); tested={}
    for size,loop in [(257,False),(2,True),(6,True),(12,True),(30,True),(60,True),(210,True)]:
        v=rng.sample(range(10**8),size)
        items=list(zip(v,v[1:]+[v[0] if loop else None]))
        rng.shuffle(items)
        s=dict(items); p,m=recover(s,v[0])
        # Only oracle code has access to positions or arithmetic on these.
        def label(k):return v[k%size] if loop else v[k] if k<size else None
        counts=[0,0]
        for i,a in enumerate(v):
            for j,b in enumerate(v):
                assert (p[a][b],m[a][b])==(label(i+j),label(i*j))
                counts[0]+=p[a][b] is not None
                counts[1]+=m[a][b] is not None
        if not loop:
            nonunits=set(s)-{v[0],s[v[0]]}
            indecomp=nonunits-{m[a][b] for a in nonunits for b in nonunits}
            primes=[i for i,a in enumerate(v) if a in indecomp]
            assert primes==[n for n in range(2,size) if all(n%k for k in range(2,math.isqrt(n)+1))]
        tested[str(size)]=dict(all_pairs=size**2,defined_add=counts[0],defined_mul=counts[1])
    # Brute-force all unary functions on tiny cycles and check both universal properties.
    exhaustive={}
    for k in range(2,8):
        s={i:(i+1)%k for i in range(k)}; p,m=recover(s,0)
        translations=set(); endos=set()
        for f in itertools.product(s,repeat=k):
            if all(f[s[x]]==s[f[x]] for x in s):translations.add(f)
            if f[0]==0 and all(f[p[x][y]]==p[f[x]][f[y]] for x in s for y in s):endos.add(f)
        assert translations=={tuple(p[x][a] for a in s) for x in s}
        assert endos=={tuple(m[x][a] for a in s) for x in s}
        exhaustive[k]=[k**k,len(translations),len(endos)]
    return dict(graphs=tested,indecomposables=primes,all_functions_translations_endos=exhaustive)

def clocks():
    records=[]
    for B in [2,3,4,5,6,7,8,9,10,12,16,20,32]:
        D=math.lcm(*range(1,B+1))
        if B<=12:
            wheels=[list(range(b)) for b in range(2,B+1)]
            start=tuple(w[0] for w in wheels)
            for t in range(1,D+1):
                for w in wheels:w.append(w.pop(0))
                assert (tuple(w[0] for w in wheels)==start)==(t==D)
        records.append([B,D])
    # Wheel sizes grow but an unbounded orbit never certifies a prime by a finite open test.
    return records

def phase_maps():
    # Circle geometry. Smooth distortions fix the basepoint.
    def h(k,e): return lambda z:z**k*cmath.exp(1j*e*z.imag)
    def degree(f,N):
        samples=[f(cmath.exp(1j*tau*j/N)) for j in range(N)]
        steps=[cmath.phase(b/a) for a,b in zip(samples,samples[1:]+samples[:1])]
        return round(math.fsum(steps)/tau),max(map(abs,steps))
    worst=0; cases=0
    for a,b in itertools.product(range(-8,9),repeat=2):
        f,g=h(a,0.43),h(b,-0.32)
        for op,target in [(lambda z:f(z)*g(z),a+b),(lambda z:f(g(z)),a*b)]:
            d,r=degree(op,256)
            assert d==target
            worst=max(worst,r);cases+=1
    alias=degree(lambda z:h(7,0)(h(6,0)(z)),64)[0]
    assert alias==-22
    return dict(tests=cases,max_phase_step=worst,undersampled_degree_42=alias)

def dynamics():
    # Overdamped single collective coordinate in periodic potential with bias.
    # EM step with additive Gaussian noise; use a hysteretic half-turn checkpoint.
    def trial(force,D,dt,seed):
        rng=random.Random(seed); q=0.; marker=up=down=0
        scale=math.sqrt(2*D*dt)
        for _ in range(round(40/dt)):
            q+=(force-sin(tau*q))*dt+scale*rng.gauss(0,1)
            while q-marker/2>=.5:marker+=1;up+=1
            while q-marker/2<=-.5:marker-=1;down+=1
        assert marker==up-down and abs(q-marker/2)<.50001
        return q,up,down
    rows=[]
    for F,D in [(0.8,0),(1.25,0),(0,.15),(.8,.15),(1.25,.15)]:
        for dt in [.005,.0025]:
            count=128 if D else 1
            trials=[trial(F,D,dt,8123+i) for i in range(count)]
            q,u,d=zip(*trials)
            if D==0:assert abs(q[0]-(30 if F>1 else math.asin(F)/tau))<.002
            rows.append(dict(F=F,D=D,dt=dt,runs=count,mean_q=statistics.mean(q),
                sd_q=statistics.pstdev(q),mean_up=statistics.mean(u),mean_down=statistics.mean(d),
                reversed=sum(x>0 for x in d),forward_only=sum(a>0 and b==0 for a,b in zip(u,d))))
    return rows

if __name__=='__main__':
    results=dict(python=sys.version.split()[0],setspace=setspace(),graphs=graph_test(),
                 clocks=clocks(),degrees=phase_maps(),dynamics=dynamics())
    pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
    print('All assertions passed')
