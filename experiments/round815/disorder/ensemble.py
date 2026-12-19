from pathlib import Path
import sys
sys.path.insert(0,'../../round718/mixing')
sys.path.insert(0,'../../round786/speeds')
from modes import *
from cell import G,b,steps,indices
N=len(G)
idx=indices(steps.values())
moves=indices(G)
T=b[moves]
tour=table(769)[1]
assert np.array_equal(np.sort(T,axis=0),np.sort(tour,axis=0))
for r in [769,770,771]:
    assert all(any(np.array_equal(x,y) for y in T) for x in table(r)[1])
P=np.eye(N)[idx].mean(0)
assert np.allclose(P,P.T)
Vblocks=[U[:,mass.round(9)==m] for m in np.unique(mass.round(9))]
H=V.T@W[0]@V
H=H/np.trace(H)
def project(K,s0):
    lam,p=np.linalg.eigh(K)
    w=np.sum((p.T@H)*p.T,axis=1)
    weighted=w@lam
    rom=np.sqrt(weighted)
    independent=1/np.sqrt(w@(1/lam))
    rms=np.sqrt(w@(np.sqrt(lam)-rom)**2)/s0
    speed=np.sqrt(lam)
    def rate(a):return np.sqrt(1-(.5*c/a)**2)
    # Fixed k at W's nominal boost. No measured velocities enter.
    k=.407/(np.sqrt(3)*c)
    omega=np.sqrt(mu+k*k*lam)
    freq_sd=np.sqrt(w@(omega-w@omega)**2)
    return [s0/c-1,rom/s0-1,independent/s0-1,rms,np.max(abs(speed/s0-1)),abs(rate(rom)-rate(s0)),abs(rate(independent)-rate(s0)),freq_sd*160,abs(w@np.exp(1j*omega*160))**2]
def fast(d):
    s0=np.sqrt(d.mean())
    curb=lambda v:v.T@(d[:,None]*v)
    out=project(curb(V),s0)
    E=np.concatenate([np.linalg.eigvalsh(curb(v)) for v in Vblocks])
    split=np.sqrt(E)/s0-1
    return out+[np.max(abs(split)),np.sqrt(np.mean(split**2)),np.max(abs(np.sqrt(d)/s0-1))]
def sample(n,nseeds,random):
    pos=random.integers(N,size=nseeds)
    bins=np.zeros((nseeds,N),int)
    rows=np.arange(nseeds)
    last=0
    for length in n:
        for j in range(length-last):
            bins[rows,pos]+=1
            pos=idx[random.integers(4,size=nseeds),pos]
        last=length
        d=1/(bins@(1/T)/length)
        yield length,d
def summary(rows):
    print('quantiles 50,95 and mean in absolute value')
    print(np.vstack([np.quantile(abs(rows),[.5,.95],axis=0),np.mean(abs(rows),axis=0)]))
    print('pass rates W rms 1%, .1%, Wmax1%, rate .003 coherent,indep',np.mean(rows[:,:9][:,[3,3,4,5,6]]<np.array([.01,.001,.01,.003,.003]),axis=0))
    if rows.shape[1]>9:print('all branches 1%,species 1%',np.mean(rows[:,[9,11]]<.01,axis=0))
if __name__=='__main__':
    np.set_printoptions(precision=7,suppress=True,linewidth=200)
    print('columns neutral/c-1 W/neutral-1 sep/neutral-1 Wrms Wmax cohRateErr indRateErr sigmaOmegaT coherence allMax allRMS speciesMax')
    for r in [769,770,771]:print('control',r,np.array(fast(1/(1/table(r)[1]).mean(0))))
    rng=np.random.default_rng(815)
    for n,d in sample([125,250,500,1000,2000,4000,8000,16000,32768],1024,rng):
        rows=np.array([fast(v)for v in d])
        print('length',n,'N',len(rows))
        summary(rows)
        print('signed mean',rows.mean(0))
        np.savetxt(f'samples{n}.txt',rows,fmt='%.8g')
