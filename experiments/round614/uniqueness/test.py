import numpy as np
from itertools import product
import sys
sys.path.insert(0,'../../round600/abelian')
from bands import graph,kernels
for nw in (1,5):
 V,hops=graph(nw)
 N=len(V)
 M=(6*np.eye(N)-np.eye(N)[hops].sum(0))/8
 x,y,z,w=V.T
 def code(v):return v%[5,5,5,nw]@[25*nw,5*nw,nw,1]
 def left(a,b,c,d,carry):
  return code(V+[a,b,c,d]+(a*y+carry*((x+a)//5))[:,None]*[0,0,1,0])
 def action(carry):
  return [left(*a,carry) for a in np.eye(4,dtype=int)]
 # exp(2πi kx/25) has continuation f(x+5)=χ_k(1)f(x)
 def U(t):
  u=np.zeros_like(M,dtype=complex)
  for k in (-2,-1,0,1,2):
   u+=np.exp(2j*np.pi*k*t*x[:,None]/25)*np.exp(2j*np.pi*k*(z[:,None]-z)/5)*((x[:,None]==x)&(y[:,None]==y)&(w[:,None]==w))/5
  assert abs(u.imag).max()<1.e-13
  return u.real
 A=U(1);R=A@M@A.T
 print('size',N,'unitarity defect, max positive offsite',abs(A@A.T-np.eye(N)).max(),max(R[0,1:]))
 for L,j in ((M,0),(R,1)):
  print('translation error, X order',max(abs(L[p[:,None],p]-L).max() for p in action(j)),5+20*j)
  xx=action(j)[0]
  t=np.arange(N)
  for _ in range(5):t=xx[t]
  assert np.all(t==left(0,0,j,0,j))
 ev,K=kernels(M);f,J=kernels(R)
 assert abs(ev-f).max()<1.e-12
 print('k1 max rays')
 xyzw=V[w==0];e=K[1,w==0]
 for h in sorted(np.unique(e.round(8)),reverse=True)[:7]:
  r=xyzw[abs(e-h)<1.e-7]
  print(h,len(r),r[:4].tolist())
 print('P2 W profile',K[2,:nw])
 print('K1 comparator max outside W',max(J[1,nw:]))
 T=lambda K:np.einsum('ix,jx,kx->ijk',K,K,K,optimize=True)/N
 a,b=T(K),T(J)
 print('T11, T12 max discrepancy',max(abs(a[1,1]-b[1,1])),max(abs(a[1,2]-b[1,2])))
 print('T12 differing entries')
 for j in np.flatnonzero(abs(a[1,2]-b[1,2])>1.e-7):
  print(j,ev[j],a[1,2,j],b[1,2,j])
 print('T122',a[1,2,2],b[1,2,2])
 print('row power differences',[(j,np.mean(K[1]**j)-np.mean(J[1]**j)) for j in (2,3,4,5)])
 print('row cube M vs R',sum(M[0]**3),sum(R[0]**3))
# Lift x to order 25 by carrying into w. The quotient by X⁵ remains H5.
u=np.zeros_like(M,dtype=complex)
for k in (-2,-1,0,1,2):
 u+=np.exp(2j*np.pi*k*x[:,None]/25)*np.exp(2j*np.pi*k*(w[:,None]-w)/5)*((x[:,None]==x)&(y[:,None]==y)&(z[:,None]==z))/5
u=u.real
L=u@M@u.T
new=action(0)
new[0]=code(V+[1,0,0,0]+y[:,None]*[0,0,1,0]+((x+1)//5)[:,None]*[0,0,0,1])
err=max(abs(L[p[:,None],p]-L).max() for p in new)
e,h=kernels(L)
print('625 nonsplit quotient lift, symmetry, spectrum, K1 and K2 discrepancies',err,abs(e-ev).max(),abs(K[1]-h[1]).max(),abs(K[2]-h[2]).max())
assert err<1.e-12 and abs(e-ev).max()<1.e-12 and abs(K[1]-h[1]).max()<1.e-8
