import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round486/mixed')
import mixed as mix
from mixed import *
import inspect
s=inspect.getsource(mix.lap)
s=s.replace('    F=np.repeat','    T[-1,-1]-=1/h**2\n    T=T+(T@T)*h**2/12\n    T[-1,-1]+=1/h**2\n    F=np.repeat')
exec(s)
mix.lap=lap
m1=.4156269377774534
m2=.81765014
def profile(job):
 w,h,R=job
 base=min([.407,.412,.414],key=lambda a:abs(np.log((m1-w)/(m1-a))))
 f=np.load(f'../../round486/mixed/rawm{base}_0.5_500.0_4_0.npz')
 r=np.arange(h/2,R,h)
 scale=(m1-w)/(m1-base)
 rr=r*np.sqrt(scale)
 X=f['A'].copy();X[:,0]-=1
 data=CubicSpline(np.r_[-f['r'][:3][::-1],f['r']],np.concatenate([X[:3][::-1],X]))(rr.clip(max=f['r'][-1]))
 data[:,0]*=np.minimum(1,f['r'][-1]/rr)[:,None]
 data*=scale
 data[:,0]+=1
 try:Y=mix.solve(data,r,w,h,4)
 except Exception as exc:print('error',job,exc,flush=True);return
 if Y is None:print('failed',job,flush=True);return
 A=mix.unpack(Y)
 flux=[]
 for j in range(1,5):
  a=A[j][:,lookup]*r[:,None]
  i=np.searchsorted(r,R*.8)
  F=0
  for d,wt in [(1,4/3),(2,-1/12)]:
   F+=wt*np.sum(np.imag(a[i-d:i].conj()*a[i:i+d]))/h
  flux.append(j*w*F*8*np.pi/25)
 print('profile',job,'w',w,'pin',Y[round(5/h),2,0],'peak',np.max(abs(Y[:,1])),'tail',r[-1]*(1-Y[-1,0].mean()),'flux',flux,flush=True)
 np.savez_compressed(f'core_{w}_{h}_{R}.npz',A=Y,r=r,w=w,flux=flux)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(profile,[(i/1000,1,500) for i in range(407,415)]))
