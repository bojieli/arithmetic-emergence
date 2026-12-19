import sys
from pathlib import Path
sys.path.insert(0,'../../round677/crossover')
from wave import *
from poles import lookup,mix
from scipy.interpolate import CubicSpline
R=1400;n=R+1
head=Path('../../round629/boundary/weak_0.bin').read_bytes()[:2540]
xx=np.arange(n);z=np.arange(5)
def harmonic(j):return np.exp(4j*np.pi*j*z/5)
def basis(x,j):return (x[:,None]*harmonic(j)).reshape(-1)/5
def add(x,j,u,k):
 v=u[:,:,None]*harmonic(j)
 x[0]+=2*v.real;x[1]+=2*k*v.imag
for tag,w,branches in [('lo',.412,[1,2]),('hi',.414,[1,2])]:
 d=m-w
 a=np.load(f'../../round666/window/core_{w}_1_500.npz')
 r0=a['r'];X=np.zeros((2,n,25,5));scale=np.sqrt(2*m*d)
 core=mix.unpack(a['A'])
 for j in range(5):
  col=core[j][:,lookup]
  v=CubicSpline(np.r_[-r0[0],r0],np.concatenate([col[:1],col]))(xx.clip(max=r0[-1]))
  if j==0:X[0]+=((v-1)*np.minimum(1,r0[-1]/np.maximum(xx,1))[:,None])[:,:,None]
  else:
   v*=np.cos(.5*np.pi*np.clip((xx-300)/80,0,1))[:,None]**2
   add(X,j,v,j*w)
 # r(X−1),rP
 X*=xx[None,:,None,None]
 B=X.transpose(0,2,3,1).reshape(2,125,n)
 if tag=='lo':
  # Record complex coefficients of three analytic j=2 orientations, carrier,
  # uniform j=0 and all five light j=-1 eigenvectors
  low=np.linalg.eigh(M(-1))[1][:,:5]
  basis0=np.array([basis(U[:,i],2) for i in range(3)]+[basis(u/5,1),basis(np.ones(25)/5,0)]+[basis(low[:,i],-1) for i in range(5)])
  assert np.max(abs(basis0@basis0.conj().T-.2*np.eye(10)))<1e-12
  basis0.conj().copy().tofile('basis.bin')
 for branch in branches:
  Z=np.zeros_like(X)
  spatial=qsp(np.minimum(xx*scale,39.99))*U[:,branch,None]
  spatial[:,0]=0
  spatial*=np.cos(.5*np.pi*np.clip((xx-250)/50,0,1))**2
  spatial/=np.linalg.norm(spatial[:,1])
  add(Z,2,spatial.T,b-lam*d)
  A=Z.transpose(0,2,3,1).reshape(2,125,n)
  with open(f'{tag}{branch}.bin','wb') as out:
   out.write(head);B.tofile(out);A.tofile(out)
  print(tag,branch,w,'norm',np.sum(abs(spatial)**2),'freq',b-lam*d)
