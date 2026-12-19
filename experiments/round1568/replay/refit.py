from estimator import transform
from math import comb
import numpy as np
def refit(X,h,g,initial,B):
 assert g.shape==(125,125) and np.array_equal(g,g.T) and (g.sum(0)==4).all()
 x=X[:,1]
 c=x[8:-8]
 acc=np.zeros_like(c)
 for k in range(1,9):
  coeff=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  acc+=coeff*(x[8+k:len(x)-8+k]-c+x[8-k:len(x)-8-k]-c)
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 def force(lam):
  U,apply,_=transform(c,lam)
  return apply(U@g-4*U)/16
 f0=force(0)
 f1=force(1)-f0
 f2=2*f1-4*(force(.5)-f0)
 f1-=f2
 check=float(abs(f0+initial*(f1+initial*f2)-force(initial)).max())
 assert check<1e-12
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def smooth(y):
  y=y-y.mean(axis=1,keepdims=True)
  return (np.lib.stride_tricks.sliding_window_view(y,13,axis=0)@w).ravel()
 a,b,d=map(smooth,(f0+B*lap-acc,f1,f2))
 coeff=[2*(d@d),3*(b@d),b@b+2*(a@d),a@b]
 roots=[float(t.real) for t in np.roots(coeff) if abs(t.imag)<1e-8]
 def loss(t):
  r=a+t*(b+t*d)
  return float(r@r)
 v=min([0.,1.]+[t for t in roots if 0<t<1],key=loss)
 assert loss(v)<=loss(initial)+1e-12
 return dict(value=v,stationary=min(roots,key=lambda t:abs(t-v)),check=check)
