from run import run as run_ref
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
 for j in range(5):
    yield ('b',280,j,'blind',2,.05,1100)
import json,hashlib
payload=Path('sealed.json').read_bytes()
assert hashlib.sha256(payload).hexdigest()==Path('commitment.txt').read_text().strip()
secret=json.loads(payload)

def run(job):
 p,D,case,kind,h,dt,T=job
 j=0
 amplitude={k:complex(*secret["cases"][case][k]) for k in ("left","right")}
 nr=round((T+35)/h)+1;nz=2*round((T+350)/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,25,nr,nz))
 A,B=profiles[p][1],profiles['a'][1]
 objects=[(0,0,'a',1-A/D if D else 1.)]
 if kind in ('blind','flat','source','clean'):
    objects=[(0,0,'a',1-2*A/D)]
    if kind in ('source','clean'):
        objects=[(x,j,p,1-A/(2*D)) for x in (-D,D)]
    if kind in ('blind',):objects += [(x,j,p,1-(B+A/2)/D) for x in (-D,D)]
 if kind in ('reverse','rad'):objects+=[(-D,j,p,1-B/D)]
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
        if kind in ('blind','clean') and center!=0:
            basis=np.exp(2j*np.pi*np.arange(5)/5)
            amp=amplitude['left' if center<0 else 'right']
            osc=.4*((amp-1)*(f@basis)[...,None]*basis.conj()).real
            f+=osc*np.sin(.5*np.pi*np.clip((rr-100)/60,0,1))[:,:,None,None,None]**2
        if kind in ('reverse','blind','source','clean') and center!=0:
            f=f[:,:,:,:,[0,4,3,2,1]]
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=4).reshape(len(rr),nz,2,25).transpose(2,3,0,1)
    if kind in ('rest','uniform','flat'):break
 if kind in ('uniform','flat'):X[0]+=scale-1
 buf=check_output(['./angular',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 raw=np.frombuffer(buf,dtype=float)
 nout=(T+1)*25*nz
 from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre,eval_legendre
 from scipy.integrate import solve_ivp,cumulative_trapezoid
 if not Path(name(job)).exists():run_ref(job)
 hist=np.load(name(job))
 w=raw[nout:].reshape(T+1,int(72/h)+1,2*int(116/h)+1,5)@np.exp(4j*np.pi*np.arange(5)/5)

 timegrid=np.arange(T+1)
 t=np.arange(400,1081)
 cx=hist['x'][t,None,None]
 v=hist['v'][t,None,None]
 gamma=(1-v*v)**(-.5)
 d,ddot=solve_ivp(lambda t,y:[y[1],-(A+B)/y[0]**2],(0,T),[D,0],t_eval=t,atol=1e-13,rtol=1e-12).y
 g=(A/d**2/(1-A/d))[:,None,None] if kind=='reverse' else cx*0
 H=g*ddot[:,None,None]
 # Remove common time phase before cubic interpolation. Restore at the event.
 rate=(hist['phi'][-1]-hist['phi'][0])/T
 w*=np.exp(-1j*rate*timegrid)[:,None,None]
 S=np.concatenate([w[:,6:0:-1,:],w],axis=1)
 R=np.array([20.,40.,60.])[:,None]
 out=dict(t=t,x=cx.ravel(),v=v.ravel(),g=g.ravel(),H=H.ravel())
 def filt(M):
    for axis in (1,2,0):M=spline_filter1d(M,axis=axis,order=3)
    return M
 S=filt(S.real)+1j*filt(S.imag)
 for N in [32,64]:
    u,weights=roots_legendre(N)
    for mode in ('lab','boost','fixed'):
        gv=g if mode=='map' else 0
        Ht=H if mode=='map' else 0
        va=v if mode=='boost' else v*0
        ga=gamma if mode=='boost' else v*0+1
        z=R*u*(1-gv*R*u)+gv*R**2/2
        Y=6+R*np.sqrt(1-u*u)*(1-gv*R*u)/h
        Z=((0 if mode=='fixed' else cx)+ga*(z-va*Ht*R**2/2))/h+S.shape[-1]//2
        tt=t[:,None,None]+ga*(va*z-Ht*R**2/2)
        assert tt.min()>=0 and tt.max()<=T and Z.min()>4 and Z.max()<S.shape[2]-4
        coord=np.array(np.broadcast_arrays(tt,Y,Z))
        obs=map_coordinates(S,coord,order=3,prefilter=False)*np.exp(1j*rate*tt)/(1+gv*R*u)
        for ell in range(7):
            out[f'{mode}_{N}_{ell}']=obs@(weights*eval_legendre(ell,u)*(ell+.5))
 np.savez_compressed('w_'+name(job),**out)
if __name__=='__main__':
 for job in jobs():
    if Path('w_'+name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
