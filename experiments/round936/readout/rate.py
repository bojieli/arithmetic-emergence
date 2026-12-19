from read import *
from scipy.signal import savgol_filter
from functools import lru_cache
@lru_cache(None)
def gain(q):
 z=np.load(f'../../round858/memory/fold_{tags[q]}_1.0_0.0625_4320_10000_145.npz')
 a=z['A'];y=z['Y'];u=z['R']*1e-6
 f=features(a)
 d=(features(a+.001*y)-features(a-.001*y))/.002
 x=d-CubicSpline(np.arange(len(f)),f)(np.arange(len(f)),1)*u[:,None]
 X=savgol_filter(x,151,2,axis=0)[625:4000];v=savgol_filter(u,151,2,deriv=1)[625:4000]
 return np.mean(X*v[:,None],0)/np.mean(X**2,0)
def predict(u,X,q,i,end):
 t=np.arange(i,end+1)
 w=6*(t-t[0])*(t[-1]-t)
 return np.r_[np.polyfit(t,u[t],1)[0],w@X[t]/w.sum()*gain(q)]*1e6
if __name__=='__main__':
 for folder,n,i in cases:
  for lo,hi in [(i,n-8)]+([(720,900),(900,1072)] if n>720 else []):
   for q in tags:
    try:u,X=test(q,folder,n,0)
    except FileNotFoundError:continue
    a=predict(u,X,q,lo,hi)
    if q=='l':b=a
    print(folder,lo,hi,q,'true mean scatter k2',np.round(a[:4],3),'contrast',np.round((a-b)[:4],3))
