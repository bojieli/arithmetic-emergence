from base import *
from scipy.optimize import minimize
def refine(m,K,n,d=1.0,rounds=14):
 k,w=quad(n,K);o,Q,V=gram(k,w,m)
 V0=V
 Q=(Q+d*d*V)/(1+d*d)
 V=(V+d*d*gram(k,w,m)[1])/(1+d*d)
 t=np.linspace(0,128,1025)
 idx=[1024];a=np.ones(1)
 for j in range(rounds):
  mats=np.array([local(o,Q,V,t[i],False) for i in idx])
  def op(a):
   return top(np.einsum('i,ijk->jk',a,mats))
  def obj(a):
   e,v=op(a)
   return e,(mats@v)@v
  if len(a)>1:
   res=minimize(obj,a,jac=True,method='SLSQP',bounds=[(0,1)]*len(a),constraints={'type':'eq','fun':lambda a:a.sum()-1,'jac':lambda a:np.ones_like(a)},tol=1e-12)
   a=res.x
  ev,v=op(a)
  f=values(o,Q,V,t,v,False)
  if ev-f.min()<2e-7 or f.argmin() in idx or j==rounds-1:break
  idx.append(f.argmin());a=np.r_[a,0.]
 return k,w,o,v,f,ev,t[idx],a
if __name__=='__main__':
 for m in masses:
  for K,n in [(.2,48),(.3,64),(.4,80),(.8,128)]:
   k,w,o,v,f,ev,t,a=refine(m,K,n)
   ts=np.linspace(-128,128,1025)
   psi=np.exp(-1j*ts[:,None]*o)@(k*v*np.sqrt(w)/o)
   df=-np.diff(np.unwrap(np.angle(psi)))*4
   print(m,K,n,f.min(),ev,f.max(),t[a>1e-4],a[a>1e-4],min(df),max(df),min(abs(psi))/max(abs(psi)),flush=True)
