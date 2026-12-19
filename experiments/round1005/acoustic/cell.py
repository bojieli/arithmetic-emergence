from cuts import *
from scipy.fft import rfft,irfft
import sys
M=(4*np.eye(125)-np.eye(125)[idx[:,1:]].sum(1))/8
assert np.all(M==M.T) and np.linalg.matrix_rank(M)==124
gap=np.linalg.eigvalsh(M)[1]
def act(y):
 a=.5*y
 for p in idx[:,1:].T:a-=y[p]*.125
 return a
def grad(x):return np.roll(x,-1,axis=1)-x
def div(x):return np.roll(x,1,axis=1)-x
def pp(b):
 g=H/b-1
 assert np.max(abs(g.mean(axis=1)))<5e-15
 x=np.cumsum(g,axis=1)
 x=np.roll(x,1,axis=1)
 x-=x.mean(1,keepdims=True)
 y=act(x)
 A=np.mean(x*y)
 # solve div(b grad phi) = M chi0
 s=-np.cumsum(y,axis=1)
 s-=H*(s/b).mean(axis=1,keepdims=True)
 B=np.mean(s*s/b)
 return x,A,B
def solve(b,h,x0):
 n=b.shape[1]
 def op(u):
  return div(b*grad(u))+h*h*act(u)
 k=4*np.sin(np.pi*np.arange(n//2+1)/n)**2
 fac=1/(k*.65+h*h*.4)
 fac0=np.r_[0.,1/(k[1:]*.65)]
 def pre(r):
  a=rfft(r)
  m=a.mean(axis=0)
  a*=fac
  a+=m*(fac0-fac)
  return irfft(a,n=n)
 rhs=-div(b)
 x=x0.copy()
 r=rhs-op(x)
 p=pre(r)
 norm=np.mean(r*p)
 for i in range(170):
  z=op(p)
  alpha=norm/np.mean(p*z)
  x+=alpha*p
  r-=alpha*z
  u=pre(r);eta=np.mean(u*r)
  if eta<1.e-24:break
  p*=eta/norm;p+=u;norm=eta
 x-=x.mean()
 r=rhs-op(x)
 defect=np.mean(r*pre(r))/min(b.min()/.65,gap/.4)
 val=np.mean(b*grad(x-x0)**2)+h*h*np.mean(x*act(x))
 flux=np.mean(b*(1+grad(x)))
 assert abs(H+val-flux)<1.e-10 and defect<1e-15
 return val,defect,i+1,x
def run(code,l,r):
 b=T[v[l:r]].T.copy()
 p,A,B=pp(b)
 for h in ([.08,.04,.02,.01,.005,.0025,.00125,.000625,.0003125,.00015625] if r-l<=2000 else [.04,.02]):
  val,defect,steps,x=solve(b,h,p)
  speed=np.sqrt(H+val);ratio=c/speed
  print(code,l,r-l,h,A,B,val,val/h**2,(h*h*A-val)/h**4,speed,ratio,.5*ratio*(1+ratio),defect,steps,flush=True)
  if h in [.04,.02] and r-l<=2000: np.savez_compressed(f'{code}_{h}.npz',x=x)
if __name__=='__main__':
 for k,l,r in intervals():
  if k in sys.argv[1:] or len(sys.argv)==1:run(k,l,r)
