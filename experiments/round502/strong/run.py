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
def jobs(lane):
 own='c' if lane==2 else 'd'
 for h,dt in [(2,.2),(2,.1),(1.5,.1)]:
    for key in [own,'a' if lane==2 else 'b']:yield(key*2,0,0,'rest',h,dt,1100)
    for p in ([own*2,own+'a',own+'b']+(['cd'] if lane==2 else [])):
        for j in ([0,1,-1] if dt==.2 else [0]):
            yield(p,220,j,'pair',h,dt,1100)
        if dt==.2:
            yield(p,220,0,'unscaled',h,dt,1100)
            yield(p,220,0,'uniform',h,dt,1100)
def run(job):
 p,D,j,kind,h,dt,T=job
 nr=round((T+35)/h)+1;nz=2*round((T+(95 if T==320 else 155))/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,25,nr,nz))
 for center,roll,tag,partner in [(-D/2,0,*p),(D/2,j,*p[::-1])]:
    scale=1-profiles[partner][1]/D if kind in ('pair','uniform') else 1.
    S=profiles[tag][0]
    for i in range(0,nr,50):
        rr=np.hypot(np.arange(i,min(i+50,nr))[:,None]*h,z[None,:]-center)
        f=S((rr*scale).clip(max=S.x[-1]))
        # Analytical neutral exterior beyond the supplied grid, zero charged components
        f[rr*scale>S.x[-1]]=0
        tail=rr*scale>S.x[-1]
        if tail.any():f[:,:,0][tail]=(-profiles[tag][1]/(rr[tail]*scale))[:,None,None]
        f[:,:,0]*=scale;f[:,:,1]*=scale**2
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=4).reshape(len(rr),nz,2,25).transpose(2,3,0,1)
    if kind in ('rest','uniform'):break
 if kind=='uniform':X[0]+=scale-1
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 a=np.frombuffer(buf,dtype=float).reshape(T+1,5,5,nz).transpose(0,3,1,2)
 W=a@np.exp(4j*np.pi*np.arange(5)/5)
 sel=abs(z)<=205
 assert np.isfinite(W).all()
 np.savez_compressed('tmp'+sys.argv[1]+'.npz',W=W[:,sel],mean=a[:,sel].mean((2,3)),z=z[sel])
 os.replace('tmp'+sys.argv[1]+'.npz',name(job))
if __name__=='__main__':
 print('tails',profiles['a'][1],profiles['b'][1],flush=True)
 for job in jobs(int(sys.argv[1])):
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
