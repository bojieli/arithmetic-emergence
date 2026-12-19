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
 kind='grad' if lane==2 else 'pair'
 for h,dt in [(2,.1),(2,.05),(1.5,.1)]:
    for key in (['a','c'] if lane==2 else ['b','d']):
        if dt!=.1 or h!=2:
            if key in 'cd':continue
        yield(key*2,0,0,'rest',h,dt,1100)
    for p in (['ab','cb','db','aa'] if h==2 and dt==.1 else ['ab']):
        for j in [0,1,-1,2,-2]:yield(p,220,j,kind,h,dt,1100)
 if lane==2:
    for j in [0,1,-1,2,-2]:yield('ab',220,j,'wide',2,.1,1100)
def run(job):
 p,D,j,kind,h,dt,T=job
 nr=round((T+35)/h)+1;nz=2*round((T+(95 if T==320 else 155))/h)+1
 z=np.arange(nz)*h-(nz//2)*h
 X=np.zeros((2,25,nr,nz))
 for center,roll,tag,partner in [(-D/2,0,*p),(D/2,j,*p[::-1])]:
    scale=1-profiles[partner][1]/D if kind in ('pair','uniform','grad','wide','reverse') else 1.
    S=profiles[tag][0]
    for i in range(0,nr,50):
        rr=np.hypot(np.arange(i,min(i+50,nr))[:,None]*h,z[None,:]-center)
        f=S((rr*scale).clip(max=S.x[-1]))
        # Analytical neutral exterior beyond the supplied grid, zero charged components
        f[rr*scale>S.x[-1]]=0
        tail=rr*scale>S.x[-1]
        if tail.any():f[:,:,0][tail]=(-profiles[tag][1]/(rr[tail]*scale))[:,None,None]
        if kind in ('grad','wide'):
            sign=-1 if center<0 else 1
            g=sign*profiles[partner][1]/(scale*D*D)
            dist=rr/D
            taper=np.cos(.5*np.pi*np.clip((dist-(.30 if kind=='grad' else .38))/.15,0,1))**2
            deriv=S((rr*scale).clip(max=S.x[-1]),1)
            f+=g*(z[None,:]-center)[:,:,None,None,None]*taper[:,:,None,None,None]*(f*np.array([1.,2.])[None,None,:,None,None]+.5*rr[:,:,None,None,None]*scale*deriv)
        f[:,:,0]*=scale;f[:,:,1]*=scale**2
        if (kind=='reverse' and center>0) or kind=='mirror':
            f=f[:,:,:,:,[0,4,3,2,1]]
        X[:,:,i:i+len(rr)]+=np.roll(f,roll,axis=4).reshape(len(rr),nz,2,25).transpose(2,3,0,1)
    if kind in ('rest','uniform','mirror'):break
 if kind=='uniform':X[0]+=scale-1
 buf=check_output(['./evolve',*map(str,[nr,nz,T,h,dt])],input=X.tobytes())
 raw=np.frombuffer(buf,dtype=float)
 nout=(T+1)*25*nz
 shell=raw[nout:].reshape(T-760+1,int(126/h)+1,2*int(245/h)+1)
 np.save("scratch.npy",shell)
 a=raw[:nout].reshape(T+1,5,5,nz).transpose(0,3,1,2)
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
