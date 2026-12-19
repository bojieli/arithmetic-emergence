"""Reproducible free wave and cochain checks, standard library Python >= 3.10."""
from itertools import product
from pathlib import Path
from random import Random
import math,json
if not __debug__:raise RuntimeError('enable assertions')
ROOT=Path(__file__).resolve().parent
def norm(A):return max(abs(x) for x in A)
def dot(A,B):return sum(a*b for a,b in zip(A,B))
def add(A,B,c=1):return [a+c*b for a,b in zip(A,B)]
def sub(A,B):return add(A,B,-1)
def flat(A):return [v for f in A for v in f]
def split(V,n):return [V[i:i+n] for i in range(0,len(V),n)]
def rank(rows,p=65521):
    # Rank over a prime field certifies a real-rank lower bound.
    assert all(p%k for k in range(2,math.isqrt(p)+1))
    basis={}
    for row in rows:
        row={j:x%p for j,x in row.items() if x%p}
        while row:
            i=min(row)
            if i not in basis:
                t=pow(row[i],-1,p)
                basis[i]={j:v*t%p for j,v in row.items()};break
            t=row[i]
            for j,val in basis[i].items():
                u=(row.get(j,0)-t*val)%p
                if u:row[j]=u
                else:row.pop(j,None)
    return len(basis)

def model(n,H,steps):
    P=list(product(range(n),repeat=3));M=len(P)
    idx={p:i for i,p in enumerate(P)}
    shift={}
    for name,(u,v,w) in zip('XYZ',[(1,0,0),(0,1,0),(0,0,1)]):
        perm=[idx[((x+u)%n,(y+v)%n,(z+w+H*x*v)%n)] for x,y,z in P]
        inv=[0]*M
        for j,k in enumerate(perm):inv[k]=j
        shift[name]=perm;shift[name.lower()]=inv
    def T(s,f):return [f[i] for i in shift[s]]
    def d(s,f):return sub(T(s,f),f)
    def grad(f):return [d(s,f) for s in 'XYZ']
    def div(V):return [sum(v) for v in zip(*(d(s,f) for s,f in zip('xyz',V)))]
    def L(f):return div(grad(f)[:2 if H else 3])
    def D(a,b):
        if H:return add(sub(a,T('Z',T('Y',a))),sub(T('X',b),T('Z',b)))
        return sub(d('X',b),d('Y',a))
    def curl(A):
        a,b,c=A
        return [add(D(a,b),c,-H),sub(d('X',c),d('Z',a)),sub(d('Y',c),d('Z',b))]
    def adj(B):
        f,g,h=B
        i,j=(sub(f,T('y',T('z',f))),sub(T('x',f),T('z',f))) if H else (sub(f,T('y',f)),d('x',f))
        return [sub(i,d('z',g)),sub(j,d('z',h)),add(add(d('x',g),d('y',h)),f,-H)]
    def bianchi(B):return add(d('Z',B[0]),D(B[1],B[2]))
    seed=Random(7100+n)
    def rand():return [seed.randrange(-4,5) for _ in P]
    f=rand();A=[rand() for _ in range(3)];B=[rand() for _ in range(3)]
    assert T('X',T('Y',f))==(T('Z',T('Y',T('X',f))) if H else T('Y',T('X',f)))
    assert norm(flat(curl(grad(f))))==norm(bianchi(curl(A)))==0
    assert dot(flat(curl(A)),flat(B))==dot(flat(A),flat(adj(B)))
    naive=norm(sub(d('X',d('Y',f)),d('Y',d('X',f))))
    assert (naive>0)==bool(H)
    # Exhaustive ranks of global field maps from basis injections, no Fourier labels.
    def images(reduced):
        for j in range((2 if reduced else 3)*M):
            x=[0]*(3*M);x[j]=1
            a,b,c=split(x,M)
            out=curl([a,b,D(a,b) if reduced else c])
            yield {k:i for k,i in enumerate(flat(out)) if i}
    full=rank(images(False))
    reduced=rank(images(True)) if H else None
    assert full==2*M-2+H and (not H or reduced==M-1)
    # Scalar recurrence with unit time step
    old=rand();now=f
    def energy(a,b):return dot(sub(a,b),sub(a,b))/2+dot(L(a),b)/8
    E0=energy(now,old)
    E=flat(adj(B));mag=flat(curl(A));maxgauss=maxbianchi=0.
    def curls(A):return flat(curl(split(A,M)))
    def adjs(B):return flat(adj(split(B,M)))
    # Cochain equations, speed 1/2, staggered dt=1/2
    tau=.25
    Einit=E;Binit=mag
    for _ in range(steps):
        old,now=now,add(add(now,sub(now,old)),L(now),-.25)
        mag=add(mag,curls(E),-tau)
        E=add(E,adjs(mag),tau)
        maxgauss=max(maxgauss,norm(div(split(E,M))))
        maxbianchi=max(maxbianchi,norm(bianchi(split(mag,M))))
    rel=abs(energy(now,old)/E0-1)
    for _ in range(steps):
        E=add(E,adjs(mag),-tau);mag=add(mag,curls(E),tau)
    rev=max(norm(sub(E,Einit)),norm(sub(mag,Binit)))
    assert max(rev,rel,maxgauss,maxbianchi)<1e-8
    return dict(n=n,geometry='Heisenberg' if H else 'cubic',sites=M,
                rank=full,reduced_rank=reduced,naive_gradient_curl=naive,
                scalar_energy_drift=rel,max_gauss=maxgauss,max_bianchi=maxbianchi,reverse=rev,steps=steps)
def frequency(n):
    # Direct plane-wave symbols from the real-space first-component formulas at Z=1.
    k=math.tau/n
    x=complex(math.cos(k),math.sin(k))-1;y=complex(math.cos(2*k),math.sin(2*k))-1
    p=math.hypot(abs(x),abs(y))
    u=(-y.conjugate()/p,x.conjugate()/p,0);v=(0,0,1)
    def gram(H):
        def df(a,b,c):return (-y*a+x*b-H*c,x*c,y*c)
        w,z=df(*u),df(*v)
        def ip(w,z):return sum(a.conjugate()*b for a,b in zip(w,z))
        a,b,c=ip(w,w).real,abs(ip(w,z)),ip(z,z).real
        return [(a+c+sign*math.hypot(a-c,2*b))/2 for sign in (-1,1)]
    low,high=gram(True)
    assert abs(low-(2*p*p/(math.sqrt(1+4*p*p)+1))**2)<1e-13
    assert abs(high-(math.sqrt(1+4*p*p)+1)**2/4)<1e-13
    assert all(abs(t-p*p)<1e-13 for t in gram(False))
    return dict(n=n,p=p,scalar_per_step=2*math.asin(p/4),cubic_continuous=p/2,
                low_continuous=math.sqrt(low)/2,high_continuous=math.sqrt(high)/2,
                reduced_continuous=p*p/2)
def main():
    data=dict(finite=[model(n,h,128) for n,h in product((3,4,5,7),(0,1))],
              dispersion=[frequency(2**j) for j in range(5,12)])
    (ROOT/'results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['finite'][-2:]);print(data['dispersion'][-3:])
if __name__=='__main__':main()
