from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
def load(tag,r,h,ap):
 primary=phase==0 or tag in ('l200','m200')
 p=Path('../../round791/uniform' if primary else '.')
 law='uniform' if primary else 'phase'+str(phase)
 a=np.loadtxt(p/f'{law}_{tag}_{h}_720_2.txt')
 y=a[a[:,2]==ap].reshape(721,-1,a.shape[1])[:,0,:]
 assert np.all(np.isfinite(y)) and np.array_equal(y[:,0],np.arange(721))
 return y
def measure(q,d,h,ap,start):
 r=dict(p=779,w=766,m=767)[q]
 pair=load((q+'w')+str(d),r,h,ap)
 iso=load(('l' if q=='w' else q)+str(d),r,h,ap)
 assert np.max(abs(pair[0,3:7]-iso[0,3:7]))<1e-11
 t=pair[:,0];s=slice(start,None);u=t[s]-t[s].mean()
 b=np.stack([np.ones(len(u)),u,u*u/2],axis=1)
 p=pair[s,6]
 X=np.column_stack([b,b*np.cos(2*p[:,None]),b*np.sin(2*p[:,None])])
 a=np.linalg.lstsq(X,(pair-iso)[s,3],rcond=None)[0][2]
 assert np.all(np.diff(iso[:,6])>0) and np.all(np.diff(pair[:,6])>0)
 age=CubicSpline(iso[:,6],t,extrapolate=False)(p)
 assert np.isfinite(age).all()
 return np.array([a*1e6,(u@age/(u@u)-1)*1e6,np.min(pair[:,5]/pair[0,5]),np.max(pair[:,4]/pair[0,4])])
for ap in [36,28,42]:
 for start in [480,540]:
  rows=[]
  for phase in range(5):
   try:z=np.stack([measure(q,200,'.04',ap,start) for q in 'wm'])
   except FileNotFoundError:continue
   rows.append(z)
   print(ap,start,phase,'W M',z[:,:2].ravel(),'M-W',z[1,:2]-z[0,:2])
  if len(rows)==5:
   s=np.array(rows)[:,:,:2]
   diff=s[:,1]-s[:,0]
   print('means ranges',s.mean(0),np.ptp(s,axis=0),'difference',diff.mean(0),np.ptp(diff,axis=0))
