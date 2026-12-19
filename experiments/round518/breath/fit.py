import numpy as np,glob
from scipy.optimize import minimize_scalar
from scipy.signal import savgol_filter
def fit(t,x):
 y=x-np.mean(x);t=t-t.mean()
 def loss(P,show=False):
  z=2*np.pi*t/P
  X=np.stack([np.ones_like(t),t,np.cos(z),np.sin(z)],axis=1)
  b=np.linalg.lstsq(X,y,rcond=None)[0]
  r=np.mean((y-X@b)**2)
  if show:return P,1-r/np.var(y),np.hypot(*b[2:]),np.arctan2(b[3],b[2])
  return r
 p=min(np.arange(100,4001,10),key=loss)
 return loss(minimize_scalar(loss,bounds=(max(100,p-10),min(p+10,4000)),method='bounded').x,True)
def compare(f,g,br):
 a,b=np.load(f),np.load(g);t=np.arange(len(a['peak']))
 for start in ([200,400] if br else [100,200]):
  sel=(t>=start)&(t<=len(t)-51)
  for u,w,x in [('amp','phase','peak'),('ac','pc','centroid')]:
   speed=lambda d:np.polyfit(t[sel],d[x][sel],1)[0]
   v=(speed(a)+speed(b))/2 if br else speed(a)
   amp=np.log(a[u]/b[u])
   rate=savgol_filter(a[w]-b[w],101,1,deriv=1)
   if not br:
    vel=savgol_filter(a[x],101,1,deriv=1)
    rate+=savgol_filter(b[w],101,1,deriv=1)*(1-np.sqrt(1-vel**2))
   T,R,A,p=fit(t[sel],amp[sel]);L,S,B,q=fit(t[sel],rate[sel])
   print(f.split('/')[-1][:-10],start,x,'v %.6f norm %.2f r2 %.4f rate %.2f r2 %.4f normCycles %.2f properPeriod %.2f'%(v,T,R,L,S,(len(t)-51-start)/T,T*np.sqrt(1-v*v)))
for f in sorted(glob.glob('r503_*/*_rest_*.trace.npz')):
 for mode in ('kick','slow','boost'):
  g=f.replace('rest',mode)
  if glob.glob(g):compare(g,f,False)
for f in sorted(glob.glob('r518_*/*_0.005_*.trace.npz')+glob.glob('r526/*_0.005_*.trace.npz')):
 g=f.replace('_0.005_','_-0.005_')
 if glob.glob(g):compare(f,g,True)
