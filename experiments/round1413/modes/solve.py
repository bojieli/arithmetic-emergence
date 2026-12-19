from pathlib import Path
import numpy as np,csv
from scipy.linalg import eigh_tridiagonal,block_diag,eig
from scipy.interpolate import CubicSpline
src=Path('../../round1387/poisson')
s=1.25
m=np.array([.4156269377774534,.3594356706798569])
def solve(pct,h,R,N):
 r,U,A,C=np.loadtxt(src/f'profile{pct}.txt').T
 x=np.arange(h,R,h)
 U,*amps=CubicSpline(s*r,np.array([U,A,C]).T/s**2)(x).T
 w0=np.loadtxt(src/f'params{pct}.txt')[:2]
 w=np.sqrt(m*m-(m*m-w0*w0)/s**2)
 b=.95/h**2
 vec=[];D=[]
 for i in range(2):
  val,V=eigh_tridiagonal(2*b+m[i]**2*(1-2*U),np.full(len(x)-1,-b),select='i',select_range=(0,N-1))
  assert abs(val[0]-w[i]**2)<1e-6
  vec.append(V)
  D.extend(val-val[0])
 Z=np.hstack([m[i]**2*amps[i][:,None]*vec[i] for i in range(2)])
 GZ=np.cumsum(x[:,None]*Z,axis=0)+x[:,None]*(np.cumsum(Z[::-1],axis=0)[::-1]-Z)
 K=2*h/.95*(Z.T@GZ)
 assert np.max(abs(K-K.T))<1e-11
 L=np.diag(D)
 W=np.diag(np.repeat(2*w,N))
 H=np.block([[0*L,W],[W,0*L]])
 def modes(K):
  M=block_diag(L-K,L)
  z,v=eig(np.block([[H*0,np.eye(len(H))],[M,-H]]))
  ix=np.flatnonzero(z.real>.001)
  ix=ix[np.argsort(z[ix].real)]
  return z[ix],v[:len(H),ix],M,max(abs(z.imag))
 if pct==35 and N==48:
  roots=modes(K*0)[0]
  check=np.sort(np.sqrt(np.array(D)+np.repeat(w*w,N))-np.repeat(w,N))
  assert max(abs(roots[:10]-check[check>.001][:10]))<1e-10
 roots,v,M,imag=modes(K)
 for k in range(4):
  f=roots[k].real
  q=v[:,k].real
  err=np.linalg.norm(M@q-f*H@q-f*f*q)/np.linalg.norm(q)
  assert err<1e-8
  def shift(r):
   j=round(r/h)-1
   return np.array([vec[i][j]@q[(2+i)*N:(3+i)*N]/(r*amps[i][j]*w[i]) for i in (0,1)])
  a,c=shift(1),shift(10)
  yield dict(beta=pct/100,h=h,R=R,N=N,mode=k+1,f=f,d0=a[0],d1=a[1],cancel=abs(a[0]-a[1])/sum(abs(a)),ratio=(c[0]-c[1])/(a[0]-a[1]),error=err,imag=imag)
rows=[]
for pct in [35,25,30,40,50,100]:
 for h,R,N in [(.25,300,48),(.25,300,80),(.25,480,128)]+([(.125,480,128)] if pct==35 else []):
  rows.extend(solve(pct,h,R,N))
  if N==128:
   for r in rows[-4:-2]:print(*(round(r[k],8) for k in ['beta','h','mode','f','d0','d1','cancel','ratio','imag']),flush=True)
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
print('max residual',max(r['error'] for r in rows),'max imaginary',max(r['imag'] for r in rows))
print('maximum frequency range',max(np.ptp([r['f'] for r in rows if r['beta']==p and r['mode']==k]) for p in set(r['beta'] for r in rows) for k in [1,2]))
