from pathlib import Path
import numpy as np
exec(Path('../../round404/geometry/check.py').read_text().split('for amp in')[0])
h=1.;N=20;size=N*625
m=np.array([1,2,-1]);off=(m@cell[:3])%5
ii=np.arange(N)[:,None];jj=np.arange(625)
u=(5*ii+off)*h
def idx1(a,d):
    target=idx(a,d)
    delta=off+m[a]*d-off[target]
    assert (delta%5==0).all()
    return (((ii+delta//5)%N)*625+target).ravel()
D=[idx1(a,j*sign)for a in range(3)for j in r for sign in (1,-1)]
b=np.tile(np.repeat(w/625000.,2),3)
base=np.arange(size).reshape(N,-1)
D+=[np.roll(base,j*sign,axis=0).ravel()for j in (1,2,4)for sign in (1,-1)]
g=np.repeat([32,14,-1],2)/(300*h*h)
D=np.stack(D,axis=1)
rev=np.arange(D.shape[1])^1
assert np.array_equal(D[D,rev],np.broadcast_to(np.arange(size)[:,None],D.shape))
def operators(x,neighbors):
    return (.75*x*x-((neighbors[:,:42]**2)*b).sum(1),
            ((x[:,None]-neighbors[:,42:])*g).sum(1))
def force(x,z):
    M,G=operators(x,z)
    return -.5*x*M-G
def step(a,x,z,dt):return 2*x-a+dt**2*force(x,z)
def energy(x,p):
    M,G=operators(x,x[D])
    return np.mean(p*p/2+x*x*M/8+x*G/2)
def initial(kind):
    rng=np.random.default_rng(515)
    if kind=='mixed':
        x=1+.16*rng.normal(size=625)+.06*np.cos(2*np.pi*u/100)*rng.normal(size=625)
        p=.05*rng.normal(size=625)+.03*np.sin(2*np.pi*u/100)*rng.normal(size=625)
    else:
        phase=4*np.pi*cell[3]/5+2*np.pi*u/100
        x=1+.18*np.cos(phase);p=.083*np.sin(phase)
    return x.ravel(),p.ravel()
def truth(x,p,dt):
    a=force(x,x[D]);prev=x-dt*p+dt**2*a/2;seq=[prev,x]
    for _ in range(round(4/dt)):seq.append(step(*seq[-2:],seq[-1][D],dt))
    y=seq[-1]
    return np.array(seq),energy(y,(y-seq[-2])/dt+dt/2*force(y,y[D]))/energy(x,p)-1
def local(seq,dt,style,latest=False):
    # Synchronous NumPy batches here consist entirely of independent nonadjacent actions,
    # except ties among same-level neighbors. Ties consume from distinct queues and write
    # to distinct queues. Read snapshots before writes to implement serializable actions.
    rng=np.random.default_rng(515)
    a,x=seq[:2].copy()
    first=x[D];second=np.zeros_like(first);length=np.ones_like(D,dtype=np.int8)
    counts=np.zeros(size,dtype=int);limit=len(seq)-2
    sweeps=0;err=0.;spread=0
    while counts.min()<limit:
        ok=(length.min(1)>0)&(counts<limit)
        if style==1:ok&=(rng.random(size)<np.where(np.arange(size)%7==0,.18,.83))
        else:ok&=(np.arange(size)%3==(2-sweeps)%3)
        sweeps+=1
        assert sweeps<4000
        ids=np.flatnonzero(ok)
        if not len(ids):continue
        before=first[ids]
        if latest:before=np.where(length[ids]==2,second[ids],before)
        new=step(a[ids],x[ids],before,dt)
        a[ids]=x[ids];x[ids]=new
        first[ids]=second[ids];length[ids]-=1
        loc=D[ids],np.broadcast_to(rev,(len(ids),len(rev)))
        where=length[loc];assert where.max()<=1
        first[loc]=np.where(where==0,new[:,None],first[loc])
        second[loc]=np.where(where==1,new[:,None],second[loc])
        length[loc]+=1
        counts[ids]+=1
        err=max(err,np.max(abs(new-seq[counts[ids]+1,ids])))
        spread=max(spread,counts.max()-counts.min())
    print('async',style,latest,'samples',counts.sum(),'err',err,'spread',spread,'batches',sweeps,flush=True)
    assert err>1e-9 if latest else err==0
def test():
    for kind in ['mixed','wave']:
        x,p=initial(kind)
        exact=truth(x,p,.0125)[0][-1]
        for dt in [.1,.05,.025]:
            seq,e=truth(x,p,dt)
            y,a=seq[-1],seq[-2]
            for _ in range(len(seq)-2):y,a=a,step(y,a,a[D],dt)
            f1=np.fft.fft(seq[-1].reshape(-1,5),axis=1)[:,1]/5
            print(kind,dt,'time err',norm(exact-seq[-1]),'energy drift',e,'echo',norm(y-x),'k1 rms',norm(np.abs(f1)),'next +p vs -p',norm(2*dt*p),flush=True)
            for style in (1,2):local(seq,dt,style)
            if dt==.1:local(seq,dt,1,True)
if __name__=='__main__':test()
