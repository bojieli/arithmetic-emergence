"""From permutation steps only, compare one measured loop with phase-blind and magnetic evolution."""
from pathlib import Path
import math,cmath,json,itertools,random
def trial(n,k):
    P=list(itertools.product(range(n),repeat=3));M=n**3
    rng=random.Random(97*n+k);rng.shuffle(P)
    J={x:i for i,x in enumerate(P)}
    X=[J[((x+1)%n,y,z)] for x,y,z in P]
    Y=[J[(x,(y+1)%n,(z+x)%n)] for x,y,z in P]
    def inv(g):
        out=[0]*M
        for i,w in enumerate(g):out[w]=i
        return out
    def go(a,x):return [x[j] for j in a]
    def compose(a,b):return go(a,b)
    Xi,Yi=inv(X),inv(Y)
    Z=compose(compose(X,Y),compose(Xi,Yi))
    root=0
    # Form the orbit chart by permutation products, with no coordinate access
    orbits={}
    for x in range(n):
        pt=root
        for y in range(n):
            row=[]
            for j in range(n):
                row.append(pt);pt=Z[pt]
            assert pt==row[0]
            orbits[x,y]=row;pt=Y[pt]
        root=X[root]
    # chart X^x Y^y Z^j corresponds to scalar physical coordinate xy+j
    assert len({i for a in orbits.values() for i in a})==M
    pos={i:(x,y,j) for (x,y),A in orbits.items() for j,i in enumerate(A)}
    w=cmath.exp(math.tau*1j*k/n)
    def project(a):return {p:sum(a[l]*w**(-j) for j,l in enumerate(A))/n for p,A in orbits.items()}
    # Only calibrate phase on the unit commutator.
    flux=w**pos[Z[root]][2]
    paths=0;werr=0.
    for a,b in itertools.product(range(n),repeat=2):
        for i in (root,X[root],Yi[root]):
            out=i
            for g,r in ((X,a),(Y,b),(Xi,a),(Yi,b)):
                for j in range(r):out=g[out]
            assert pos[out][:2]==pos[i][:2]
            werr=max(werr,abs(w**(pos[out][2]-pos[i][2])-flux**(a*b)))
            paths+=1
    def tick(u,v,c):
        return {(x,y):u[x,y]-v[x,y]+.25*(c**(-y)*u[(x+1)%n,y]+c**y*u[(x-1)%n,y]+u[x,(y+1)%n]+u[x,(y-1)%n]) for x,y in orbits}
    U=[rng.randrange(-3,4)*4**24 for _ in P]; V=[0]*M
    a,b=project(U),project(V)
    mag,old=a,b;nil,prev=a,b
    error=control=ref=0
    for step in range(24):
        V,U=U,[U[i]-V[i]+(U[X[i]]+U[Xi[i]]+U[Y[i]]+U[Yi[i]])//4 for i in range(M)]
        old,mag=mag,tick(mag,old,flux);prev,nil=nil,tick(nil,prev,1)
        data=project(U)
        error+=sum(abs(data[p]-mag[p])**2 for p in data)
        control+=sum(abs(data[p]-nil[p])**2 for p in data)
        ref+=sum(abs(data[p])**2 for p in data)
    err=math.sqrt(error/ref);null=math.sqrt(control/ref)
    assert err<1.e-12 and werr<1.e-12
    assert null>.1 if k else null<1e-12
    return dict(n=n,k=k,loop_trials=paths,loop_err=werr,relative_wave=err,relative_plain=null)
rows=[trial(n,k) for n in (5,7,9,11) for k in range(n)]
print(sum(r['loop_trials'] for r in rows),max(r['loop_err'] for r in rows),max(r['relative_wave'] for r in rows),min(r['relative_plain'] for r in rows if r['k']))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
