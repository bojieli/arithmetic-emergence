import sys,numpy as np
sys.path.insert(0,'../../round482/ybranch')
import weak as W
from candidate import c
from scipy.linalg import null_space
from scipy.optimize import root
old=W.D;g=np.arange(25).reshape(5,5)
P=np.eye(25)[g[np.ix_((2*np.arange(5))%5,(2*np.arange(5))%5)].ravel()]
def update(x):
 B=(1-x)*old+x*(P@old@P.T)
 G=B+2*W.mu*np.eye(25)
 W.K=.5*(B-G@np.linalg.pinv(B)@G)
def vec(v):
 z=v[::2]+1j*v[1::2]
 a=np.r_[1,z,z[::-1]]
 return a/np.linalg.norm(a)
def grad(a):
 u=W.U@a
 return W.U.conj().T@(2*(W.K@abs(u)**2)*u+2*u.conj()*(W.L@(u*u)))/25
def error(v):
 a=vec(v);z=grad(a)-2*W.E(a)*a
 return z[1:3].copy().view(float)
def curv(a):
 basis=null_space(a[None].conj())
 basis=np.column_stack([basis,basis*1j])
 def q(p):return ((W.E(a+p)+W.E(a-p))/2-W.E(p)-W.E(a)-2*W.E(a)*np.vdot(p,p).real)*2
 M=np.array([[(q(p+r)-q(p-r))/4 for r in basis.T] for p in basis.T])
 return np.linalg.eigvalsh(M)
if __name__=='__main__':
 s=(c[1:3]/c[0]).copy().view(float)
 for x in np.linspace(0,1,6):
  update(x);v=root(error,s,tol=1e-11);s=v.x
  for tag,a in [('pure',np.eye(5)[0].astype(complex)),('original',c),('continued',vec(s))]:
   print(x,tag,'E',round(W.E(a),8),'misfit',np.linalg.norm(grad(a)-2*W.E(a)*a),'overlap',abs(c@a.conj()),'curv',np.round(curv(a),5))
