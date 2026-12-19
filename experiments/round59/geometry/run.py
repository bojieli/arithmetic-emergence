"""Python 3. CPU-only scalar heat traces of the finite spatial operators."""
from math import pi,sin,cos,exp,log2,fsum,sqrt
from pathlib import Path
import hashlib,json,itertools,cmath
root=Path(__file__).resolve().parent
assert hashlib.sha256((root/'protocol.md').read_bytes()).hexdigest()=='2b1cdbf337d63de280bad4f4609d7dd32e0093f6e4c63db1b0b8d9bea924aa11'
H=.25
T=[2.**k for k in range(-2,13)]
def roots(q,t):
    c=5*(3-2*cos(2*pi*q/5))
    a,b=[sqrt(3+i*sqrt(9-c/5)) for i in (1,-1)]
    pts=[-4,-a,-b,b,a,4]
    def poly(x):return x*((x*x-10)*x*x+c)-t
    ans=[]
    for j,(l,r) in enumerate(zip(pts,pts[1:])):
        sign=(-1)**j
        assert sign*poly(l)<0<sign*poly(r)
        for i in range(50):
            m=(l+r)*.5
            if sign*poly(m)<0:l=m
            else:r=m
        ans.append((l+r)*.5)
    return ans
def check():
    err=0
    for q,u,v in itertools.product(range(1,5),[0,.3,1.4],[0,-.6,pi/5]):
        a=[[2*cos(v+2*pi*q*i/5) if i==j else cmath.exp(1j*u) if (j-i)%5==1 else cmath.exp(-1j*u) if (i-j)%5==1 else 0 for j in range(5)] for i in range(5)]
        eig=roots(q,2*cos(5*u)+2*cos(5*v))
        for x in eig:
            det=0j
            for p in itertools.permutations(range(5)):
                val=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
                for i,j in enumerate(p):val*=x*(i==j)-a[i][j]
                det+=val
            err=max(err,abs(det))
    assert err<1e-10
    return err
def axis(n):
    vals=[4*sin(pi*i/n)**2/H**2+sin(pi*i/(5*n))**2 for i in range(5*n)]
    return [fsum(exp(-t*x) for x in vals) for t in T]
def xy(n,axis_trace):
    # Magnetic q and -q paired. Coarse momenta i and -i give equal spectra.
    vals=[4*sin(pi*i/n)**2/H**2 for i in range(n//2+1)]
    w=[1]+[2]*(n//2-1)+[1]
    accum=[[] for t in T]
    for i,x in enumerate(vals):
        for j in range(i+1):
            en=x+vals[j]
            m=w[i]*w[j]*(1 if i==j else 2)*10
            t=4-H*H*en
            modes=[en+.25*(4-r) for q in (1,2) for r in roots(q,t)]
            for z,s in enumerate(T):
                if s*en>90:break
                accum[z].append(m*sum(exp(-s*a) for a in modes))
    return [b*b+fsum(extra) for b,extra in zip(axis_trace,accum)]
def observer(K):
    slopes=[-2*log2(b/a) for a,b in zip(K,K[1:])]
    window=slopes[T.index(16):T.index(128)+1]
    votes=[d for d in (2,3,4) if any(all(abs(x-d)<=.15 for x in window[i:i+3]) for i in (0,1))]
    return dict(slopes=slopes,window=window,decision=votes[0] if len(votes)==1 else None)
res=dict(times=T,det_error=check(),cases=[])
for n in [64,128,256,512]:
    a=axis(n);b=xy(n,a)
    for d in (2,3,4):
        for short in ([False,True] if n==512 and d>2 else [False]):
            k=[x*y**(d-2-int(short))*(z if short else 1) for x,y,z in zip(b,a,axis(16))]
            out=observer([v/k[0] for v in k])
            print(n,d,short,out['decision'],*[round(r,4) for r in out['window']])
            res['cases'].append(dict(N=n,d=d,one_short=short,K=k,**out))
    assert abs(b[-1]-1)<.05
def direct():
    # Verify heat trace on the one-cell XY group by a positive walk expansion.
    mass={(0,0,0):1.0}
    t=2.0
    coeff=exp(-t)
    val=0
    for j in range(50):
        val+=coeff*mass.get((0,0,0),0)
        out={}
        for (x,y,z),v in mass.items():
            for s in (-1,1):
                for key in [((x+s)%5,y,z),(x,(y+s)%5,(z+s*x)%5)]:
                    out[key]=out.get(key,0)+v/4
        mass=out
        coeff*=t/(j+1)
    # n=1 has no distinct Nyquist mode.
    alt=axis(1)[T.index(t)]**2+10*sum(exp(-.25*t*(4-r)) for q in (1,2) for r in roots(q,4))
    assert abs(125*val-alt)<1e-11
    return dict(walk=125*val,spectral=alt)
res['cell_check']=direct()
def hidden():
    # Distinct 3-regular fibres, same cardinality. Gap certificate from exact spectra.
    cases=[]
    for prism in (False,True):
        adj=[[(v//3)*3+(v+i)%3 for i in (1,2)]+[(v+3)%6] if prism else list(range(3*(1-v//3),3*(2-v//3))) for v in range(6)]
        tri=sum(w in adj[v] for u in range(6) for v in adj[u] for w in adj[u])/6
        assert tri==(2 if prism else 0)
        spec=[0,2,3,3,5,5] if prism else [0,3,3,3,3,6]
        mat=[[int(i==j) for i in range(6)] for j in range(6)]
        for power in range(1,7):
            mat=[[3*mat[i][j]-sum(mat[k][j] for k in adj[i]) for j in range(6)] for i in range(6)]
            assert sum(mat[i][i] for i in range(6))==sum(x**power for x in spec)
        cases.append(dict(prism=prism,triangles=tri,spectrum=spec,first_hidden=spec[1]/H**2))
    return cases
res['hidden']=hidden()
def walk(f):
    # Lift to Z^d for six steps, since all spatial periods exceed six.
    vals=[]
    for x0 in range(5):
        mass={(x0,0,0):1}
        for _ in range(6):
            out={}
            for (x,y,z),v in mass.items():
                for s in (-1,1):
                    for k in ((x+s,y,z),(x,y+s,(z+s*f[x%5])%5)):
                        out[k]=out.get(k,0)+v
            mass=out
        vals.append(mass.get((x0,0,0),0))
    return vals
res['weak_six_walks']=[walk(f) for f in (range(5),[0,1,0,1,2])]
def hard(n,d):
    # Exact neutral Fourier projection for kinetic cutoff 0.04.
    from collections import defaultdict
    modes=[]
    for i in range(5*n//2+1):
        e=4*sin(pi*i/n)**2/H**2+sin(pi*i/(5*n))**2
        if e<.04:modes.append((e,2 if i else 1))
    shells=[]
    for tup in itertools.combinations_with_replacement(range(len(modes)),d):
        e=sum(modes[i][0] for i in tup)
        if e>=.04:continue
        m=len(set(itertools.permutations(tup)))
        for i in tup:m*=modes[i][1]
        shells.append((e,m))
    ts=[32,64,128,256,512,1024,2048]
    k=[fsum(m*exp(-s*e) for e,m in shells) for s in ts]
    ds=[-2*log2(b/a) for a,b in zip(k,k[1:])]
    print(n,d,[round(x,4) for x in ds])
    return dict(n=n,d=d,times=ts,K=k,slopes=ds)
res['hard_cut']=[hard(n,d) for n in (512,2048) for d in (2,3,4)]
(root/'results.json').write_text(json.dumps(res,indent=2)+'\n')
