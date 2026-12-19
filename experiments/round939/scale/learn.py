from rate import *
from numpy.lib.stride_tricks import sliding_window_view
def windows(x,n):
 a=np.cumsum(np.vstack((np.zeros(x.shape[1]),x)),axis=0)
 return (a[n:]-a[:-n])/n
def design2(u,x,n,sel):
 t=np.arange(n)
 w=t*(n-1-t);w=w/w.sum()
 v=(t-t.mean())/np.sum((t-t.mean())**2)
 F=np.column_stack([np.convolve(x[:,i],w,'valid') for i in sel])
 return F,np.convolve(u,v[::-1],'valid')
@lru_cache(None)
def data(q):
 z=np.load(f'../../round858/memory/fold_{tags[q]}_1.0_0.0625_4320_10000_145.npz')
 a=z['A'];y=z['Y'];u=z['R']*1e-6
 f=features(a)
 d=(features(a+.001*y)-features(a-.001*y))/.002
 x=d-CubicSpline(np.arange(len(f)),f)(np.arange(len(f)),1)*u[:,None]
 return u,x
def learn(q,sel,n=151,reg=.01):
 X,v=design2(*data(q),n,sel)
 X=X[480:3900];v=v[480:3900]
 scale=np.mean(X**2,0)**.5
 w=np.linalg.lstsq(X/scale,v,rcond=reg)[0]/scale
 return w,np.mean((v-X@w)**2)**.5/np.mean(v**2)**.5
@lru_cache(None)
def sample(q,folder,n):
 return test(q,folder,n,0)
def score(sel,reg):
 E=[]
 for folder,n,i in cases:
  for lo,hi in [(i,n-8)]+([(720,900),(900,1072)] if n>720 else []):
   for q in tags:
    try:u,X=sample(q,folder,n)
    except FileNotFoundError:continue
    w,err=learn(q,sel,151,reg)
    x,v=design2(u[lo:hi+1],X[lo:hi+1],hi-lo+1,sel)
    a=np.array([v[0],x[0]@w])*1e6
    if q=='l':b=a
    else:E.append(a-b)
 a=np.array(E);return a[:,0],a[:,0]-a[:,1]
if __name__=='__main__':
 for s in [[0],[0,1],[0,2],[0,1,2],[0,1,2,3],[0,1,2,3,4,5]]:
  for reg in [.01,.001,.0001]:
   a,b=score(s,reg)
   print(s,reg,round(np.mean(b*b)**.5,2),np.round(b,2))
 print('raw',np.mean(a*a)**.5,a)
