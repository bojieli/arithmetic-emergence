import numpy as np,sys
sys.path.insert(0,'../../round815/disorder')
from ensemble import idx,T,N,P,c
from itertools import product
from collections import defaultdict
from pathlib import Path
def bridge(n,rng):
    start=rng.integers(N);x=start
    visits=[np.eye(N)[start]]
    for j in range(n):visits.append(visits[-1]@P)
    p=[]
    for j in range(n):
        p.append(x)
        v=idx[:,x];q=visits[n-1-j][v]
        x=v[rng.choice(4,p=q/q.sum())]
    assert x==start
    return np.array(p)
def lattice(n,rng):
    m=np.array([[bridge(n,rng)for _ in range(n)]for _ in range(2)])
    m[0]=m[0].T
    return m
def geom(n):
    s=n*n;eye=np.eye(s).reshape(n,n,s)
    D=np.stack([np.roll(eye,-1,axis=j)-eye for j in [0,1]]).reshape(2*s,s)[:,:-1]
    E=np.repeat(np.eye(2),s,axis=0)
    return D,E
def solve(n,path):
    D,E=geom(n)
    b=T[path].T
    H=D.T@(b[:,:,None]*D)
    # corrector for both unit directions, and transfer matrix G mapping local loads to bond strains
    G=(D@np.linalg.inv(H))@D.T
    S=E-G@(b[:,:,None]*E)
    A=E.T@(b[:,:,None]*S)/(n*n)
    return A,G,S
def audit(n,path,A,S):
    D,E=geom(n);b=T[path].T
    K=S.swapaxes(1,2)@(b[:,:,None]*S)/(n*n)
    assert np.max(abs(K-A))<1e-9
    assert np.max(abs(D.T@(b[:,:,None]*S)))<1e-8
    assert np.min(np.linalg.eigvalsh(A.mean(0)))>=c*c-1e-10
    for i,p in enumerate(path.reshape(2,n,n)):
        assert np.all((idx[:,p]==np.roll(p,-1,axis=i)).any(axis=0))
def gap(A):
    v=np.linalg.eigvalsh(A)**.5
    return (v[...,1]-v[...,0])/np.sqrt(np.mean(v*v,axis=-1))
def stat(n,path,A):
    K=A.mean(0); k=np.trace(K)/2
    s=np.linalg.eigvalsh(A)**.5
    # ratio of transverse adjacent offset equality to random coincidence; reported as fraction
    frac=np.mean([np.mean(p==np.roll(p,-1,axis=1-i))for i,p in enumerate(path.reshape(2,n,n))])
    return [K[0,0],K[1,1],K[0,1],k,gap(K),np.median(gap(A)),np.sqrt(np.mean((s/np.sqrt(k)-1)**2)),frac,len(np.unique(path))]
def options():
    lut=defaultdict(list)
    for x in range(N):
        for a,b,c0 in product(range(4),repeat=3):
            y=idx[a,x];z=idx[b,y];end=idx[c0,z]
            lut[x,end].append((y,z))
    return lut
lut=options()
def run(n,seed,maxsweep,arm,out):
    rng=np.random.default_rng([830,n,seed])
    path=lattice(n,rng).ravel()
    sites=np.arange(2*n*n).reshape(2,n,n)
    neigh=np.stack([np.stack([np.roll(p,-j,i)for j in [-1,0,1,2]],axis=-1)for i,p in enumerate(sites)]).reshape(-1,4)
    A,G,S=solve(n,path)
    audit(n,path,A,S)
    accepted=proposed=0
    for sweep in range(maxsweep+1):
        if sweep in [0,1,3,10,maxsweep]:
            audit(n,path,A,S)
            print(n,seed,arm,sweep,accepted,proposed,*stat(n,path,A),file=out,flush=True)
        if sweep==maxsweep:break
        for site,q in zip(rng.integers(2*n*n,size=2*n*n),rng.random(2*n*n)):
            a,x,y,d=neigh[site]
            choices=lut[path[a],path[d]]
            u,v=choices[int(q*len(choices))]
            if u==path[x] and v==path[y]:continue
            proposed+=1
            if arm=='neutral':
                path[x],path[y]=u,v;accepted+=1
                continue
            b1=T[u]-T[path[x]];b2=T[v]-T[path[y]]
            g11=G[:,x,x];g22=G[:,y,y];g12=G[:,x,y]
            z1=1+b1*g11;z2=1+b2*g22
            det=z1*z2-b1*b2*g12*g12
            Q=np.array([[b1*z2,-b1*b2*g12],[-b1*b2*g12,b2*z1]]).transpose(2,0,1)/det[:,None,None]
            U=S[:,[x,y],:]
            delta=(U.swapaxes(1,2)@Q@U)/(n*n)
            loss=delta[:,0,0].mean() if arm=='x' else np.trace(delta.mean(0))/2
            if loss>=-1e-12: continue
            accepted+=1
            path[x],path[y]=u,v
            A+=delta
            B=G[:,:,[x,y]]
            Z=B@Q
            S-=Z@U
            G-=Z@B.swapaxes(1,2)
        if arm=='neutral' and sweep+1 in [1,3,10,maxsweep]:A,G,S=solve(n,path)
    check=solve(n,path)[0]
    assert np.max(abs(A-check))<1e-9
    return path
if __name__=='__main__':
    n,count,steps=map(int,sys.argv[1:4])
    with open(f'panel{n}.txt','w')as f:
        print('n seed arm sweeps accepted changed x y xy trace gap medianGap speedRMS equalFr visits',file=f)
        for seed in range(count):
            for arm in ['neutral','trace','x']:
                p=run(n,seed,steps,arm,f)
                print(n,seed,arm,*p)
