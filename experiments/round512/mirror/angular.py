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
  for D in ([220,260] if dt==.05 else [220]):
   for kind in ['reverse','uniform']:
    yield ('w',D,0,kind,h,dt,1100)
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
 buf=check_output(['./angular',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 raw=np.frombuffer(buf,dtype=float)
 nout=(T+1)*25*nz
 from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre,eval_legendre
 W=raw[nout:].reshape(T+1,int(72/h)+1,2*int(72/h)+1,5)@np.exp(4j*np.pi*np.arange(5)/5)
 a=raw[:nout].reshape(T+1,5,5,nz).transpose(0,3,1,2)
 center=a[:,nz//2,0]@np.exp(4j*np.pi*np.arange(5)/5)
 out=dict(center=center,check=np.max(abs(center-W[:,0,W.shape[-1]//2])))
 S=np.concatenate([W[:,6:0:-1,:],W],axis=1)
 R=np.array([20,40,60])[:,None]
 for N in [32,64]:
    u,w=roots_legendre(N)
    u=np.r_[u,1.,0.]
    Y=6+R*np.sqrt(1-u*u)/h
    Z=R*u/h+S.shape[-1]//2
    tt=np.arange(T+1)[:,None,None]
    coord=np.array(np.broadcast_arrays(tt,Y,Z))
    def sample(M):
        return map_coordinates(spline_filter1d(spline_filter1d(spline_filter1d(M,axis=1,order=3),axis=2,order=3),axis=0,order=3),coord,order=3,prefilter=False)
    obs=sample(S.real)+1j*sample(S.imag)
    for ell in [0,2,4,6]:
        out[f'l{ell}_{N}']=obs[:,:,:N]@(w*eval_legendre(ell,u[:N])*(ell+.5))
    out['axis'],out['eq']=obs[:,:,-2],obs[:,:,-1]
 np.savez_compressed('tmp.npz',**out)
 os.replace('tmp.npz',name(job))
if __name__=='__main__':
 for job in jobs():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
