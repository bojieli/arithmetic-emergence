from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
def load(tag,r,h,ap):
 p=Path('../../round%d/late'%r if r!=779 else '.')
 a=np.loadtxt(p/f'tour_{tag}_{h}_720_2.txt')
 y=a[a[:,2]==ap].reshape(721,-1,a.shape[1])[:,0,:]
 assert np.all(np.isfinite(y)) and np.array_equal(y[:,0],np.arange(721))
 return y
def measure(q,d,h,ap,start):
 r=dict(p=779,w=766,m=767)[q]
 pair=load(('pair' if q=='w' else q+'w')+str(d),r,h,ap)
 iso=load('iso' if q=='w' else q+str(d),r,h,ap)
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
for h in ['.04','.08']:
 for ap in [36,28,42]:
  for start in [480,540]:
   for d in [200,240]:
    rows=[]
    for q in 'wmp':
     try:rows.append(measure(q,d,h,ap,start))
     except FileNotFoundError:break
    if not rows:continue
    z=np.array(rows)
    print(h,ap,start,d,'wmp'[:len(z)],'a,age,norm,width',z)
    if len(z)==3:
     a,s,n,w=z.T
     gap=np.ptp(a)/np.mean(a)
     print('P-M P-W',z[2,:2]-z[1,:2],z[2,:2]-z[0,:2],'gap',gap,np.ptp(s),'pass',gap<.10 and np.ptp(s)<100 and min(n)>.7 and max(w)<1.3)
