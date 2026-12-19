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
def name(job):return job[1]+str(job[0])+'.npz'
def jobs():return [(j,k) for j in range(5) for k in ['case','zero','flat']]
import json,hashlib
payload=Path('sealed.json').read_bytes()
assert hashlib.sha256(payload).hexdigest()==Path('commitment.txt').read_text().strip()
secret=json.loads(payload)

def run(job):
 case,mode=job
 item=secret['cases'][case] if mode!='dev' else dict(json.loads(Path('prior563.json').read_text())['cases'][case],distance=260)
 D=item['distance']
 p,j,kind,h,dt,T='b',0,('flat' if mode=='flat' else 'blind'),2,.05,1100
 amplitude={k:(0 if mode=="zero" else complex(*item[k])) for k in ('left','right')}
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
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 raw=np.frombuffer(buf,dtype=float)
 nout=(T+1)*25*nz
 shell=raw[nout:-(T+1)].reshape(T-760+1,int(126/h)+1,2*int(245/h)+1)
 a=raw[:nout].reshape(T+1,5,5,nz).transpose(0,3,1,2)
 ix=nz//2
 points=np.column_stack([a[:,ix-20,0,0],a[:,ix,0,0],a[:,ix+20,0,0],raw[-(T+1):]])[400:881]
 if mode in ('case','dev'):np.savez('spatial_'+name(job),raw=points)
 from scipy.signal import savgol_filter
 W=a@np.exp(4j*np.pi*np.arange(5)/5)
 fit=abs(z)<=140
 z=z[fit];W=W[:,fit]
 powr=np.sum(abs(W)**2,axis=2)
 def integ(y):return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
 def sample(f,x):
    k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
    c=f.c[:,k,np.arange(T+1)]
    d=x-z[k]
    return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
 from scipy.integrate import cumulative_trapezoid
 xa=integ(powr);xb=integ(powr*z)
 x=np.zeros(T+1)
 def diff(f):return sample(f,x+40)-sample(f,x-40)
 for _ in range(6):x=diff(xb)/diff(xa)
 v=savgol_filter(x,41,3,deriv=1)
 x=savgol_filter(x,41,3)
 if kind in ('source','clean'):x*=0;v*=0
 val=sample(CubicSpline(z,W[:,:,0],axis=1),x)

 t=np.arange(900,1101)
 out=dict(fixed=np.unwrap(np.angle(W[:,len(z)//2,0])),mean=a[:,ix].mean((1,2)),phi=np.unwrap(np.angle(val)),amp=abs(val),x=x,v=v)
 from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre
 S=np.concatenate([shell[:,6:0:-1,:],shell],axis=1)
 S=spline_filter1d(spline_filter1d(spline_filter1d(S,axis=1,order=3),axis=2,order=3),axis=0,order=3)
 R=np.arange(52,115,4)[:,None]
 for N in [32,64]:
    u,w=roots_legendre(N)
    for l in [-4,-2,-1,1,2,4]:
        Y=6+(R+l)*np.sqrt(1-u*u)/h
        Z=x[t,None,None]/h+(R+l)*u/h+S.shape[-1]//2
        tt=t[:,None,None]-R+l-760
        coord=np.array(np.broadcast_arrays(tt,Y,Z))
        out[f'm0_{N}_{l}']=map_coordinates(S,coord,order=3,prefilter=False)@(w*.5)
 np.savez_compressed('tmp.npz',**out)
 os.replace('tmp.npz',name(job))
if __name__=='__main__':
 for job in [(i,'dev') for i in range(5)]+jobs():
    if Path(name(job)).exists():continue
    run(job);print('done',job,flush=True)
