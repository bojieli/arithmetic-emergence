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
 for j in range(-6,5):
    yield ('b',260,j,'blind',2,.05,1100)
import json,hashlib
payload=Path('sealed.json').read_bytes()
assert hashlib.sha256(payload).hexdigest()==Path('commitment.txt').read_text().strip()
secret=json.loads(payload)

def run(job):
 p,D,case,kind,h,dt,T=job
 j=0
 if case>=0: amplitude={k:complex(*secret["cases"][case][k]) for k in ("left","right")}
 else: amplitude=dict(zip(('left','right'),[(0,0),(1,1),(-1,-1),(-1,1),(1j,1j),(1j,1)][case+6]))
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
 N=64
 u,w=roots_legendre(N)
 R=np.array([20.,40.])[:,None]
 Y=6+R*np.sqrt(1-u*u)/h;Z=R*u/h+int(116/h)
 s=raw[nout:].reshape(T+1,int(72/h)+1,2*int(116/h)+1,5)[400:1081]
 a=np.concatenate([s[:,6:0:-1],s],axis=1)
 for ax in (0,1,2):a=spline_filter1d(a,axis=ax,order=3)
 coord=np.array(np.broadcast_arrays(np.arange(len(s))[:,None,None],Y,Z))
 vals=np.stack([map_coordinates(a[:,:,:,j],coord,order=3,prefilter=False) for j in range(5)],axis=3)
 def leg(A,norm=True):
    z=np.stack([A@(w*eval_legendre(l,u)*(l+.5)) for l in range(3)],axis=2)
    return z[:,:,1:]/z[:,:,:1] if norm else z[:,:,1:]
 out=dict(variance=leg(((vals-vals.mean(3,keepdims=True))**2).sum(3)),intensity=leg(abs(vals@np.exp(4j*np.pi*np.arange(5)/5))**2),raw=leg(vals[:,:,:,0],False))
 np.savez_compressed('spatial_'+name(job),**out)
if __name__=='__main__':
 for job in jobs():
    if Path('spatial_'+name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
