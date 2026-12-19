from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
def load(tag,r,h,ap):
 p=Path('.')
 a=np.loadtxt(p/f'uniform_{tag}_{h}_720_2.txt')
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
for h in ['.02','.04']:
 for ap in [36,28,42]:
  for start in [480,540]:
   for d in [200]:
    rows=[]
    for q in 'wm':
     try:rows.append(measure(q,d,h,ap,start))
     except FileNotFoundError:break
    if not rows:continue
    z=np.array(rows)
    print(h,ap,start,d,'wmp'[:len(z)],'a,age,norm,width',z)
    if len(z)==2:print('M-W', z[1,:2]-z[0,:2])
    if len(z)==3:
     a,s,n,w=z.T
     gap=np.ptp(a)/np.mean(a)
     print('M-W',z[1,:2]-z[0,:2],'P-M P-W',z[2,:2]-z[1,:2],z[2,:2]-z[0,:2],'gap',gap,np.ptp(s),'pass',gap<.10 and np.ptp(s)<100 and min(n)>.7 and max(w)<1.3)

try:
 a=load('l200',779,'.04',36)
 b=np.loadtxt('uniform_w200_.04_720_2.txt').reshape(721,2,3,10)[:,1,1,:]
 print('reflection max diff',np.max(abs(a[:,3:]-b[:,3:]*[-1,1,1,1,1,1,-1]),axis=0))
except FileNotFoundError:pass
