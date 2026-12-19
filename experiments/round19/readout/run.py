"""Python 3.10+, standard library."""
import json, math, random, cmath, itertools
from pathlib import Path
from collections import defaultdict,Counter
from math import pi,cos,sin

def advance(s,g,p,c):
    x,y,w,a,b=s
    d=1 if g.isupper() else -1
    if g in 'Xx':x+=d
    if g in 'Yy':
        y+=d;a+=d*x;b+=d*x
    if g in 'Ww':
        w+=d;z=d*(x%2 if c=='parity' else c*x);a+=z;b+=z
    if g in 'Ss':a+=d
    return (x,y,w,a%p,b%p)

def loop(p,c,m,n,x=0):
    s=(x,0,0,0,0)
    for g,k in [('X',m),('W',n),('X',-m),('W',-n)]:
        for _ in range(abs(k)):s=advance(s,g if k>=0 else g.lower(),p,c)
    assert s[:3]==(x,0,0) and s[3]==s[4]
    return s[3]

def squares(c):
    origin=(0,)*5
    count=0
    for seq in itertools.product('XxYyWwSs',repeat=4):
        seen=[origin]
        for g in seq:seen.append(advance(seen[-1],g,12,c))
        if seen[-1]==origin and len(set(seen[:-1]))==4:count+=1
    return count//2

def blind():
    count=0
    p=12
    for c,x,a,b,g in itertools.product([0,1,-1,5,'parity'],range(-4,5),range(p),range(p),'XxYyWwSs'):
        start=(x,1,0,a,b)
        def project(s):return s[:3]+((s[3]-s[4])%p,)
        assert project(advance(start,g,p,c))==project(advance(start,g,p,0))
        count+=1
    return count

def moments(B,K,U=16):
    origin=(0,0,0);a={origin:1.};out=[1.]
    for t in range(10):
        new=defaultdict(float)
        for d,v in a.items():
            if d==origin:new[d]-=U*v
            for i,k in enumerate((K[0]-B*d[1],K[1]+B*d[0],K[2])):
                for sign in [-1,1]:
                    nb=list(d);nb[i]+=sign
                    new[tuple(nb)]-=2*cos(k/2)*v
        a=new;out.append(a[origin])
    return out

def finite():
    error=0.;e4=0.;decoded=0
    base=moments(0,(0,)*3)[4]
    for p in [11,12,48]:
        for r in range(p):
            B=2*pi*r/p
            for K in [(0,)*3,(.2,-.3,.7),(-1.2,.1,-.32)]:
                a=moments(B,K);b=moments(-B,K)
                error=max(error,max(abs(x-y)/max(1,abs(x)) for x,y in zip(a,b)))
                if K==(0,)*3:
                    e4=max(e4,abs(a[4]-base+128*(1-cos(B))))
                    x=1+(a[4]-base)/128
                    assert round(p*math.acos(max(-1.,min(1.,x)))/(2*pi))==min(r,p-r)
                    decoded+=1
    assert e4<1e-9 and error<1e-12
    return dict(sign_relative_error=error,fourth_absolute_error=e4,neutral_fourth=base,unsigned_inversions=decoded)

def inversion():
    checks=0
    for p in [5,11,12,16,48]:
        for c,m,n in itertools.product(range(p),range(-5,6),range(-5,6)):
            z=loop(p,c,m,n)
            # Joint (2,-1) vs equal (1,1) and neutral (1,-1).
            read=lambda u,v:cmath.exp(2j*pi*(u*z+v*z)/p)
            assert round(cmath.phase(read(2,-1))*p/(2*pi))%p==c*m*n%p
            assert abs(read(1,-1)-1)<1e-10
            if p%2==0:
                a=loop(p,c+p//2,m,n)
                assert abs(cmath.exp(4j*pi*a/p)-read(1,1))<1e-10
            checks+=1
    return checks

def noisy():
    rng=random.Random(819)
    out=[]
    for p in [12,48,192]:
        for sigma,flip in [(0.,.15),(.03,0.),(.03,.15),(.03,.5)]:
            counts=[0,0,0]
            N=6000
            for _ in range(N):
                # Unit rectangle with uniformly unknown signed coefficient.
                c=rng.randrange(p)
                phi=2*pi*loop(p,c,1,1)/p
                obs=[]
                for j in range(11):
                    y=(-1 if rng.random()<flip else 1)*phi+rng.gauss(0,sigma)
                    obs.append(cmath.exp(1j*y))
                decode=lambda z:round(cmath.phase(z)*p/(2*pi))%p
                votes=Counter(decode(v) for v in obs)
                # Estimate magnitude then orientation. Folding is biased near 0 and pi.
                folded=sum(complex(v.real,abs(v.imag)) for v in obs)
                sign=1 if sum(1 if v.imag>=0 else -1 for v in obs)>0 else -1
                est=[decode(obs[0]),votes.most_common(1)[0][0],sign*decode(folded)%p]
                for j,x in enumerate(est):counts[j]+=int(x==c)
            out.append(dict(p=p,sigma=sigma,flip=flip,N=N,single=counts[0],plurality11=counts[1],fold11=counts[2]))
    return out

def main():
    data=dict(projected_edges=blind(),squares={str(c):squares(c) for c in [0,1,-1,5,'parity']},
              finite=finite(),inversions=inversion(),noise=noisy(),
              parity=[loop(12,'parity',m,1) for m in range(6)])
    print(data)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
