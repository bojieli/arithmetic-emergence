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
 for h,dt in [(2,.05),(2,.1),(1.5,.1)]:
  yield ('b',0,0,'rest',h,dt,1100)
  for D in ([220,260] if h==2 else [220]):
   for kind in ['uniform','reverse','pair','source']:
    yield ('b',D,0,kind,h,dt,1100)
   if dt==.05:
    for j in [1,-1,2,-2]:
        for kind in (['reverse','pair'] if D==220 else ['reverse']):
            yield ('b',D,j,kind,h,dt,1100)
def run(job):
 p,D,j,kind,h,dt,T=job
 nr=round((T+35)/h)+1;nz=2*round((T+300)/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,25,nr,nz))
 A,B=profiles['a'][1],profiles['b'][1]
 objects=[] if kind=='source' else [(0,0,'b',1-2*A/D if D else 1.)]
 if kind not in ('rest','uniform'):
    objects+=[(z0,j,'a',1-((0. if kind=='source' else B)+A/2)/D) for z0 in [-D,D]]
 for center,roll,tag,scale in objects:
    S=profiles[tag][0]
    for i in range(0,nr,50):
        rr=np.hypot(np.arange(i,min(i+50,nr))[:,None]*h,z[None,:]-center)
        f=S((rr*scale).clip(max=S.x[-1]))
        # Analytical neutral exterior beyond the supplied grid, zero charged components
        f[rr*scale>S.x[-1]]=0
        tail=rr*scale>S.x[-1]
        if tail.any():f[:,:,0][tail]=(-profiles[tag][1]/(rr[tail]*scale))[:,None,None]
        f[:,:,0]*=scale;f[:,:,1]*=scale**2
        if kind=='reverse' and center!=0:
            f=f[:,:,:,:,[0,4,3,2,1]]
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=4).reshape(len(rr),nz,2,25).transpose(2,3,0,1)
    if kind in ('rest','uniform','mirror'):break
 if kind=='uniform':X[0]+=scale-1
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 raw=np.frombuffer(buf,dtype=float)
 nout=(T+1)*25*nz
 shell=raw[nout:].reshape(T-760+1,int(126/h)+1,2*int(245/h)+1)
 a=raw[:nout].reshape(T+1,5,5,nz).transpose(0,3,1,2)
 ix=nz//2
 W=a[:,ix,0]@np.exp(4j*np.pi*np.arange(5)/5)
 t=np.arange(900,1101)
 out=dict(phi=np.unwrap(np.angle(W)),amp=abs(W),mean=a[:,ix].mean((1,2)),sym=np.max(abs(a[:,ix+10]-a[:,ix-10])))
 from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre
 S=np.concatenate([shell[:,6:0:-1,:],shell],axis=1)
 S=spline_filter1d(spline_filter1d(spline_filter1d(S,axis=1,order=3),axis=2,order=3),axis=0,order=3)
 R=np.arange(52,115,4)[:,None]
 for N in [32,64]:
    u,w=roots_legendre(N)
    for l in [-4,-2,-1,1,2,4]:
        Y=6+(R+l)*np.sqrt(1-u*u)/h
        Z=(R+l)*u/h+S.shape[-1]//2
        tt=t[:,None,None]-R+l-760
        coord=np.array(np.broadcast_arrays(tt,Y,Z))
        out[f'm0_{N}_{l}']=map_coordinates(S,coord,order=3,prefilter=False)@(w*.5)
 np.savez_compressed('tmp.npz',**out)
 os.replace('tmp.npz',name(job))
if __name__=='__main__':
 for job in jobs():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
