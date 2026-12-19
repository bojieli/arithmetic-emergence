import sys
from pathlib import Path
sys.path.insert(0,'../../round671/selection')
exec(Path('../../round671/selection/universal.py').read_text().split('for w in [.407')[0])
from scipy.interpolate import CubicSpline
from scipy.sparse import diags
from scipy.linalg import solve_banded
qsp=CubicSpline(np.r_[0.,r],np.r_[0.,q])
@lru_cache(None)
def block(j):
 mu,v=np.linalg.eigh(M(j));out=[]
 for mass in np.unique(mu.round(10)):
  mask=abs(mu-mass)<1e-9
  out.append((mu[mask].mean(),v[:,mask]))
 return out
def rates(w,h=1.,R=800,branch=2):
 d=m-w;scale=np.sqrt(2*m*d)
 om=2*w-b+lam*d
 r=np.arange(h/2,R,h);L=len(r)
 s=r*scale
 Y=1-(d/m)*sol.sol(np.minimum(40,s))[2]*np.minimum(1,40/s)
 F=sol.sol(np.minimum(40,s))[0]
 def prod(v,j):return v@M(j).T
 T=diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2
 T=T+(T@T)*h*h/12
 B=np.stack([np.roll(np.pad(T.diagonal(j),(0,abs(j))),max(0,j)) for j in range(2,-3,-1)]).astype(complex)
 def solve(j,k,y):
  t=np.zeros_like(y)
  for a,v in block(j):
   nu=k*k-a*Y[-1]**2
   p=2*nu/(1+np.sqrt(1+h*h*nu/3+0j))
   p=np.sign(k)*np.sqrt(p) if p.real>0 else 1j*np.sqrt(-p)
   g=np.exp(2j*np.arcsin(h*p/2))/h**2
   Z=B.copy()
   Z[2]+=a*Y**2-k*k
   Z[2,-1]-=g+h*h/12*(4/h**2*g-g*g)
   Z[1,-1]+=g/12; Z[3,-2]+=g/12
   t+=solve_banded((2,2),Z,-(y*r[:,None])@v.conj(),check_finite=False)@v.T
  return t/r[:,None]
 A={0:np.broadcast_to(Y[:,None],(L,25)),-1:(d/m)*F[:,None]*u.conj()}
 for j in [-2,-3]:
  src=sum(A[t]*prod(A[l]*A[j-l-t],j-t)/2 for t in A for l in A if j-l-t in A)
  A[j]=solve(j,j*w,src)
 X={2:qsp(np.minimum(s,39.99))[:,None]*U[:,branch]/r[:,None]}
 for j in [1,0,-1]:
  src=sum(X[t]*prod(A[l]*A[j-t-l],j-t)/2+A[l]*prod(X[t]*A[j-t-l],j-l) for t in X for l in A if j-t-l in A)
  X[j]=solve(j,j*w-om,src)
 def flux(t):
  x=t*r[:,None];i=int(.7*L)
  return sum(weight*np.sum(np.imag(x[i-delta:i].conj()*x[i:i+delta]))/h for delta,weight in [(1,4/3),(2,-1/12)])
 norm=2*b*np.sum(abs(X[2]*r[:,None])**2)*h
 z0=-flux(X[0])/norm;z1=-flux(X[-1])/norm
 return np.array([z0,z1,z0+z1])
if __name__=='__main__':
 for w in [.407,.412,.413,.414,.415,.4154]:
  for i in range(3):
   print('rates',w,i,*rates(w,branch=i),flush=True)
