from score import load,c,P,k0
import numpy as np
from scipy.optimize import minimize
Z=1/c.b[P]
# Frequencies of directed edges between group offsets. Row and column sums must agree.
nbr=np.array([[c.I[c.mul(s,g)] for s in c.steps.values()] for g in c.G])
A=np.repeat(np.eye(125),4,axis=0).T
B=np.eye(125)[nbr.ravel()].T
F=A-B
C=np.vstack([F[:-1],np.ones(500)])
rhs=np.r_[np.zeros(124),1.]
# Projected tangent at all-edges-positive balanced occupation
U,s,Vh=np.linalg.svd(C,full_matrices=False)
assert s.min()>1e-6
H=(A-A@Vh.T@Vh)
print('rank allowed occupation variations',np.linalg.matrix_rank(H,tol=1e-10))
def value(p,u):
 a=p@Z
 return u@(1/a)/k0-1,-Z@(u/a**2)/k0
for tag in ['weak','mixed','pure']:
 w=load(tag)
 for alpha in [0,.60,.90,.99,1.]:
  u=(1-alpha)*w+alpha/125
  x=np.ones(500)/500
  v,d=value(A@x,u)
  q=-H.T@d
  if alpha==1:
   assert np.linalg.norm(q)<1e-12
   continue
  q=q/max(abs(q))*.001
  assert max(abs(C@q))<1e-11
  delta=(A@q)@Z
  g=-(u*delta).sum()*k0
  curv=(u*delta**2).sum()*k0**2
  t=min(1,-g/(4*curv),.25/k0/max(abs(delta)))
  xn=x+t*q
  assert t>0 and xn.min()>0 and max(abs(C@xn-rhs))<1e-11
  e=value(A@xn,u)[0]
  assert e<0
  # Bound best possible energy saving if arbitrary positive compliances with fixed sum are allowed.
  lower=np.sqrt(u).sum()**2/125-1
  print(tag,alpha,'t',t,'relative cost',e,'lower',lower,'rms speed',np.std(1/np.sqrt((A@xn)@Z)),flush=True)
