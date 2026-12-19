import numpy as np,os,sys,time
from pathlib import Path
from scipy.interpolate import CubicSpline
from subprocess import check_output
def load(w):
 p=Path('native_'+w+'_4.npz')
 if not p.exists():p=Path('../../round488/array')/p
 d=np.load(p)
 raw=np.stack((d['X']-1,d['P']),axis=1)
 r=d['r']
 return CubicSpline(r,raw,axis=0),-np.mean(r[480:721]*raw[480:721,0].mean((1,2)))
profiles=dict(a=load('0.394591845'),b=load('0.407'),c=load('0.38798'),d=load('0.3894'))
def name(job):return '_'.join(map(str,job))+'.npz'
def jobs():
 for p,dt in [('ab',.1),('cb',.1),]:
    for j in (0,1,2,-2,-1):
        for tag in ('negative','half','twice'):yield(p,220,j,tag,2,dt,1100)
    yield(p,220,0,'none',2,dt,1100)
def run(job):
 p,D,j,kind,h,dt,T=job
 nr=round((T+35)/h)+1;nz=2*round((T+(95 if T==320 else 155))/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,25,nr,nz))
 for center,roll,tag,partner in [(-D/2,0,*p),(D/2,j,*p[::-1])]:
    scale=1-profiles[partner][1]/D if D else 1.
    S=profiles[tag][0]
    for i in range(0,nr,50):
        rr=np.hypot(np.arange(i,min(i+50,nr))[:,None]*h,z[None,:]-center)
        f=S((rr*scale).clip(max=S.x[-1]))
        # Analytical neutral exterior beyond the supplied grid, zero charged components
        f[rr*scale>S.x[-1]]=0
        tail=rr*scale>S.x[-1]
        if tail.any():f[:,:,0][tail]=(-profiles[tag][1]/(rr[tail]*scale))[:,None,None]
        if center>0 and tag=='b':
            u=np.clip((rr-(140 if kind=='far' else 100))/60,0,1)
            taper=np.sin(.5*np.pi*u)**2
            if kind=='both':part=f-f.mean(-1,keepdims=True)
            else:
                k=2 if kind=='carrier' else 1
                basis=np.exp(2j*np.pi*k*np.arange(5)/5)
                part=.4*((f@basis)[...,None]*basis.conj()).real
            f={'negative':-1,'half':.5,'twice':2,'none':0}[kind]*taper[...,None,None,None]*part
        f[:,:,0]*=scale;f[:,:,1]*=scale**2
        if (kind=='reverse' and center>0) or kind=='mirror':
            f=f[:,:,:,:,[0,4,3,2,1]]
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=4).reshape(len(rr),nz,2,25).transpose(2,3,0,1)
    if kind in ('rest','uniform','mirror'):break
 X[0]-=profiles['b'][1]/D
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 a=np.frombuffer(buf,dtype=float).reshape(T+1,5,5,nz).transpose(0,3,1,2)
 W=a@np.exp(4j*np.pi*np.arange(5)/5)
 sel=abs(z)<=205
 assert np.isfinite(W).all()
 np.savez_compressed('tmp'+sys.argv[1]+'.npz',W=W[:,sel],mean=a[:,sel].mean((2,3)),z=z[sel])
 os.replace('tmp'+sys.argv[1]+'.npz',name(job))
if __name__=='__main__':
 print('tails',profiles['a'][1],profiles['b'][1],flush=True)
 for job in jobs():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
