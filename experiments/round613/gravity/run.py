from observe import *
from pathlib import Path
from subprocess import check_output
import time,os
def load(tag):
 d=np.load(tag+'.npz')
 return CubicSpline(d['r'],np.stack((d['X'],d['P']),axis=1),axis=0),float(d['A'])
profiles={k:load(tag) for k,tag in zip('pwm',['pure','weak','mixed'])}
def name(job):return 'compact/'+'_'.join(map(str,job))+'.npz'
def jobs():
 for h,dt in [(2,.05),(2,.1),(1.5,.1)]:
    for p in ('pp','ww'):yield (p,0,0,'rest',h,dt,1100)
    for D in (220,260):
        for p in ('pp','pw','ww'):yield(p,D,0,'pair',h,dt,1100)
 for p in ('pp','pw','ww'):
    for j in [-1,1]:yield(p,220,j,'pair',2,.1,1100)
    yield(p,220,0,'unscaled',2,.1,1100)
 yield('mm',0,0,'rest',2,.1,1100)
 yield('mm',260,0,'pair',2,.1,1100)
def run(job):
 p,D,j,kind,h,dt,T=job
 nr=round((T+35)/h)+1;nz=2*round((T+155)/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,5,nr,nz))
 for center,roll,tag,partner in [(-D/2,0,*p),(D/2,j,*p[::-1])]:
    scale=1-profiles[partner][1]/D if kind=='pair' else 1.
    S,A=profiles[tag]
    for i in range(0,nr,50):
        rr=np.hypot(np.arange(i,min(i+50,nr))[:,None]*h,z[None,:]-center)
        f=S((rr*scale).clip(max=S.x[-1]))
        tail=rr*scale>S.x[-1]
        f[tail]=0;f[:,:,0][tail]=(-A/(rr[tail]*scale))[:,None]
        f[:,:,0]*=scale;f[:,:,1]*=scale**2
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=3).transpose(2,3,0,1)
    if kind=='rest':break
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 a=np.frombuffer(buf,dtype=float).reshape(T+1,5,nz).transpose(0,2,1)
 W=a@np.exp(4j*np.pi*np.arange(5)/5)
 assert np.isfinite(W).all()
 sel=abs(z)<=205
 if kind=='rest':
    a0=W[:,nz//2]
    out=dict(phi=np.unwrap(np.angle(a0)),amp=abs(a0))
 else:
    out={}
    for width in (30,40,50):
        for side in [-1,1]:
            X,V,phi,amp,grad=observe(job,side,width,z[sel],W[:,sel,None])
            out[f'obs{width}_{side}']=np.stack([X,V,phi,grad])
            out[f'amp{width}_{side}']=amp
 np.savez_compressed('tmp.npz',**out)
 os.replace('tmp.npz',name(job))
if __name__=='__main__':
 print([p[1] for p in profiles.values()],flush=True)
 for job in jobs():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
