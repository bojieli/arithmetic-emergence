"""Exact character tests and a driven local wave experiment using Python 3."""
import math,cmath,itertools,random,json
from math import gcd,lcm,tau
from pathlib import Path

def cover(M,p,B,w):
    # All (phase order mod p) pairs with a lift to the selected spatial tag.
    d=gcd(M,p)
    orders=[(m,n) for m in range(p) for n in range(p) if (m+B*n-w)%d==0]
    missed=[(a,b) for a in range(p) for b in range(p)
            if not any((m*a+n*b-a*b)%p==0 for m,n in orders)]
    assert (not missed)==((w-B)%d==0 and (B if (p//d)%2==0 else 2*B)%d==0),(M,p,B,w,d,missed)
    ok=all((w-B*a)%gcd(M,p//gcd(a,p))==0 for a in range(p))
    assert ok==(not missed)
    return missed

def fixed(p):
    counts=[0]*p
    for a,b in itertools.product(range(p),repeat=2):counts[a*b%p]+=1
    assert max(counts)==sum(gcd(a,p) for a in range(p))
    if p<=12:
        for m,n in itertools.product(range(p),repeat=2):
            hist=[0]*p
            for a,b in itertools.product(range(p),repeat=2):hist[(a*b-m*a-n*b)%p]+=1
            assert hist==[counts[(k+m*n)%p] for k in range(p)]
    return max(counts)

def orderbook(M,p,w):
    out=[]
    assert gcd(M,p)==1
    for j in range(p):
        m=next(x for x in range(-(p*M//2),p*M) if x%p==j and x%M==w)
        out.append(m)
    return out

def ph(u):return cmath.exp(1j*tau*u)
def local(M,p,B,w,a,b,rng,sigma,steps,disable):
    x,y,r=[rng.random() for _ in range(3)]
    def phases(A,c,t):
        return [[ph(t+A*i/M+c*j/p+rng.gauss(0,sigma)/tau) for j in range(p)] for i in range(M)]
    A=phases(1,a,x);Z=phases(B,b,y);R=ph(r)
    orders=orderbook(M,p,w)
    if disable:orders=[orders[1]]*p
    F=[[0j]*p for _ in range(M)]
    for i,j in itertools.product(range(M),range(p)):
        z=Z[i][(j+1)%p]*Z[i][j].conjugate()
        u=A[i][j]*R.conjugate()
        for k,m in enumerate(orders):
            weight=sum((z*ph(-k/p))**t for t in range(p))/p
            F[i][j]+=weight*R*(u**m if m>=0 else u.conjugate()**(-m))
    # Physical-space centered wave recurrence. Exact input oscillators.
    dt=.5/steps
    U=[[0j]*p for i in range(M)]
    V=[[.5*dt**2*f for f in row] for row in F]
    for l in range(1,steps):
        osc=cmath.exp(1j*l*dt)
        W=[[2*V[i][j]-U[i][j]+dt*dt*(V[(i-1)%M][j]+V[(i+1)%M][j]+
            V[i][(j-1)%p]+V[i][(j+1)%p]-5*V[i][j]+osc*F[i][j])
            for j in range(p)] for i in range(M)]
        U,V=V,W
    # Blind fixed spatial projection and full residue scan.
    arr=[sum(V[i][j]*ph(-i*w/M) for i in range(M))/M for j in range(p)]
    peaks=[abs(sum(arr[j]*ph(-j*k/p) for j in range(p))/p) for k in range(p)]
    ans=max(range(p),key=lambda k:peaks[k])
    k=a*b%p
    omega=math.sqrt(1+4*math.sin(math.pi*w/M)**2+4*math.sin(math.pi*k/p)**2)
    assert omega>1
    h=abs((cmath.exp(.5j)-math.cos(.5*omega)-1j*math.sin(.5*omega)/omega)/(omega**2-1))
    return ans==k,abs(h-peaks[k]),max(peaks[:k]+peaks[k+1:]),peaks[k]

def simulate(M,p,B,w,sigma,steps,disable=False,reps=1):
    rng=random.Random(170)
    trials=[local(M,p,B,w,a,b,rng,sigma,steps,disable) for _ in range(reps)
            for a,b in itertools.product(range(p),repeat=2)]
    return dict(M=M,p=p,B=B,w=w,orders=orderbook(M,p,w),sigma=sigma,steps=steps,
                disable=disable,trials=len(trials),hits=sum(t[0] for t in trials),
                max_error=max(t[1] for t in trials),max_false=max(t[2] for t in trials),
                min_target=min(t[3] for t in trials))
def commutator(p):
    total=0
    for a,b in itertools.product(range(p),repeat=2):
        # X^a, Y^b are supplied as translations. Compose four maps without
        # multiplying a and b to obtain the central increment.
        x,y,z=2,1,3%p
        for op,t in [('X',a),('Y',b),('X',-a),('Y',-b)]:
            if op=='X':x+=t
            else:
                y+=t
                for _ in range(abs(t)):z=(z+(x if t>0 else -x))%p
        assert (x,y,z)==(2,1,(3+a*b)%p)
        total+=1
    return total
def main():
    cases=0
    for M,p in itertools.product(range(2,11),repeat=2):
        for B,w in itertools.product(range(M),repeat=2):
            cover(M,p,B,w);cases+=1
    controls=[]
    for M,p,B,w in [(2,4,1,1),(3,3,1,1),(5,5,1,1),(6,6,1,1),(6,6,3,3),(8,8,1,2),(2,2,1,1),(3,5,2,1),(23,48,4,5)]:
        bad=cover(M,p,B,w)
        controls.append(dict(M=M,p=p,B=B,w=w,forbidden=len(bad),sample=bad[:5]))
    sims=[simulate(3,5,2,1,0,s) for s in (16,32,64)]
    sims += [simulate(3,5,2,1,0,32,True),simulate(5,6,2,3,0,32)]
    sims += [simulate(3,5,2,1,s,16,reps=20) for s in (.03,.1,.25)]
    assert all(z['hits']==z['trials'] for z in (sims[0],sims[1],sims[2],sims[4]))
    assert sims[3]['hits']==fixed(5)
    big=orderbook(23,48,5)
    for a,b in itertools.product(range(48),repeat=2):
        assert (big[b]*a)%48==a*b%48 and big[b]%23==5
    info=dict(commutator=sum(commutator(p) for p in (2,3,4,5,6,12,48)),cases=cases,controls=controls,fixed={p:fixed(p) for p in [2,3,4,5,6,7,8,9,10,11,12,23,48]},sims=sims,large_orders=big)
    print(info)
    Path(__file__).with_name('results.json').write_text(json.dumps(info,indent=2)+'\n')
if __name__=='__main__':main()
