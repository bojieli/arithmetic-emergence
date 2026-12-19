from read import *
from scipy.signal import savgol_filter
def fit(q):
 z=np.load(f'../../round858/memory/fold_{tags[q]}_1.0_0.0625_4320_10000_145.npz')
 a=z['A'];y=z['Y'];u=z['R']*1e-6
 f=features(a)
 d=(features(a+.001*y)-features(a-.001*y))/.002
 x=d-CubicSpline(np.arange(len(f)),f)(np.arange(len(f)),1)*u[:,None]
 for n in [61,151,301]:
  loc=slice(550+n//2,4000)
  X=savgol_filter(x,n,2,axis=0)[loc]
  for m in [0,1]:
   v=savgol_filter(u,n,2,deriv=m)[loc]
   print(q,n,m,'corr',np.round(np.corrcoef(np.column_stack((X,v)).T)[-1,:-1],3),'gain',np.round(np.mean(X*v[:,None],0)/np.mean(X**2,0),3))
for q in tags:fit(q)
