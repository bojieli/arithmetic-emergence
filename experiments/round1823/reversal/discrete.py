import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
B=.95/4
M=np.array([.4156269377774534,.3594356706798569])**2
A=4*B/M[1]
def solve(scale,h):
 from scipy.interpolate import CubicSpline
 q=CubicSpline(np.arange(1025)/8,np.loadtxt(f'profile-{scale}.txt'),axis=0)(np.arange(2049)/16)
 n=len(q)-1
 target=q[1,1:3]
 def residual(v):
  y,z0,z1=v[:-2].reshape(n+1,3).T
  z=np.array([z0,z1]).T
  F=y*y/(y*y+A);R=(z*z)@M/B
  H=1+F*R;Hy=2*y*A*R/(A+y*y)**2
  dy=np.diff(y)/h
  w=(dy[1:]**2+dy[:-1]**2)*.5
  ry=np.diff(.5*(H[1:]+H[:-1])*dy)/h-.5*Hy[1:-1]*w
  rz=B*np.diff(z,2,axis=0)/h**2+z[1:-1]*(v[-2:]-M*(F[1:-1]*w)[:,None])
  return np.r_[v[:3],np.column_stack([ry,rz]).ravel(),dy[-1]-1,z[-1],z[1]-target]
 v=np.r_[q[:,:3].ravel(),q[0,3:]**2]
 m=len(v);col=np.arange(m-2)
 for it in range(8):
  r=residual(v)
  if abs(r).max()<1e-10:break
  rows=[];cols=[];vals=[]
  for j in range(11):
   c=col[j::9] if j<9 else [m-11+j]
   u=v.astype(complex);u[c]+=1e-20j
   d=residual(u).imag/1e-20
   ix=np.flatnonzero(d)
   rows.extend(ix);vals.extend(d[ix])
   if j>=9:cols.extend([c[0]]*len(ix))
   else:
    k=np.where(ix>=m-2,1,ix//3)
    cols.extend(3*(k+((j//3-k+1)%3)-1)+j%3)
  v-=spsolve(coo_matrix((vals,(rows,cols)),shape=(m,m)).tocsc(),r)
 print(scale,h,it,abs(residual(v)).max(),np.sqrt(v[-2:]))
 assert abs(residual(v)).max()<1e-10
 np.savetxt(f'profile-{scale}-{h}.txt',np.column_stack([v[:-2].reshape(n+1,3),np.broadcast_to(np.sqrt(v[-2:]),(n+1,2))]))
for scale in (1.25,1.5):
 if scale==1.5:M=np.loadtxt("spectrum.txt")[[24,34]]
 for h in (.0625,):solve(scale,h)
