import sys,os
sys.path.insert(0,'../../round485/locking')
from run import B,W,mass
from pathlib import Path
import numpy as np,subprocess
settings={'lo':(.8,1.2),'hi':(1.2,.8),'eq':(1.,1.)}
def prepare(seed,N,L,E,neutral=True):
    rng=np.random.default_rng(seed)
    M=int(.6*L/(2*np.pi))
    q=2*np.pi*np.arange(1,M+1)[:,None]*np.arange(N)/N
    p=(np.vstack((np.cos(q),np.sin(q))).T@rng.normal(size=(2*M,25))).reshape(N,5,5)
    if not neutral:p-=p.mean((1,2),keepdims=True)
    return p*np.sqrt(2*E/np.mean(p*p))
def run(label,E,linear=False,L=256,h=2,dt=.1,seeds=8,warm=400,T=2048,neutral=True):
    path=Path('traces')/f'{label}_{E}_{int(linear)}_{L}_{h}_{dt}_{warm}.npz'
    if not neutral:path=path.with_name('filtered_'+path.name)
    if path.exists() and not os.getenv('REBUILD'):return
    N=L//h
    c=settings[label]
    obs=[];stats=[]
    for seed in range(seeds):
        p=prepare(seed+1,N,L,E,neutral)
        out=np.frombuffer(subprocess.check_output(['./ensemble',*map(str,[N,h,dt,*c,int(linear),warm,T])],input=p.tobytes()+B.tobytes()),dtype=float)
        trace=out[:T*4*N].reshape(T,2,2,N)
        ids=np.arange(1,9)*L//256
        obs.append(np.fft.rfft(trace,axis=-1)[...,ids])
        x,p=out[T*4*N:].reshape(2,N,5,5)
        u=2*(x-1) if linear else x*x
        energy=((u-np.roll(u,1,1))**2+(u-u[:,np.arange(5)[:,None],(np.arange(5)[None,:]+np.arange(5)[:,None])%5])**2).mean()/64
        ks=[]
        for w,v in zip(W,[1,*c]):
            d=(np.roll(x,1,0)-x)@w
            energy+=.5*(v/h)**2*(d*d+(d-np.roll(d,1,0))**2/12).mean()
            ks.append(.5*((p@w)**2).mean())
        stats.append([(energy+sum(ks))/E-1,*ks,x.mean()-1,x.min(),x.max()])
    np.savez_compressed(path,y=np.array(obs,dtype='complex64'),stats=stats,c=c,dt=dt,h=h,L=L,E=E)
    print(path,max(abs(np.array(stats)[:,0])),flush=True)
if __name__=='__main__':
    Path('traces').mkdir(exist_ok=True)
    for l in settings:run(l,.001,True,seeds=1)
    for E in [.001,1e-5]:
        for l in settings:run(l,E)
