import numpy as np
from math import comb
def transform(c,lam):
 rho=c.mean(axis=1,keepdims=True);y=c-rho
 w=rho+lam*y
 U=rho*rho-1+2*rho*y+lam*y*y
 def apply(v):return w*v+(1-lam)*(y*v).mean(axis=1,keepdims=True)
 def inv(f):
  common=(1-lam)*(y*f/w).mean(axis=1,keepdims=True)/(1+(1-lam)*(y/w).mean(axis=1,keepdims=True))
  return (f-common)/w
 return U,apply,inv
def solve(trace,h,lam):
 m=8
 X=trace[:,1,:]
 c=X[m:-m]
 a=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  a+=w*(X[m+k:len(X)-m+k]-c+ (X[m-k:len(X)-m-k]-c))
 left=(10-h)*(trace[m:-m,0]-c)/(10*h*h)
 right=(10+h)*(trace[m:-m,2]-c)/(10*h*h)
 U0,apply,inv=transform(c,lam)
 U=U0
 Y=4*U+16*inv(a)
 L,R=16*inv(left),16*inv(right)
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(x):return np.lib.stride_tricks.sliding_window_view(x,13,axis=0)@w
 U,Y,L,R=map(avg,(U,Y,L,R))
 coef,_,rank,_=np.linalg.lstsq(U,np.column_stack((Y,L,R)),rcond=3e-6)
 cy,cl,cr=np.hsplit(coef,3)
 def pair(y,l,r):
  dot=lambda a,b:np.sum(a*b,axis=0)
  ll,lr,rr,yl,yr=dot(l,l),dot(l,r),dot(r,r),dot(y,l),dot(y,r)
  det=ll*rr-lr**2
  return np.stack([yl*rr-yr*lr,yr*ll-yl*lr])/np.where(det>1e-12*ll*rr,det,np.nan)
 B=pair(Y-U@cy,L-U@cl,R-U@cr)
 adj=cy-B[0]*cl-B[1]*cr
 np.fill_diagonal(adj,-np.inf)
 order=np.argsort(adj,axis=0)[::-1]
 weights=np.take_along_axis(adj,order,axis=0)
 gap=float(np.min(weights[3]-weights[4]))
 g=np.zeros((125,125),dtype=bool)
 np.put_along_axis(g,order[:4],True,axis=0)
 ok=gap>=.1 and np.array_equal(g,g.T) and np.all(B>0)
 refit=np.full((2,125),np.nan)
 if ok:
  obs=avg(a-apply(U0@g-4*U0)/16)
  refit=pair(obs,avg(left),avg(right))
 ok=bool(ok and np.all(refit>0))
 return g,B,refit,ok,gap,rank
