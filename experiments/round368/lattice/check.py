import numpy as np
from pathlib import Path
import math
from fractions import Fraction as F
D=np.fromfile('profile16.bin');m,A,tb,*y=D[:8];psi,s=D[9:].reshape(2,-1)
N=50
x=np.arange(N)[:,None,None,None];z=np.arange(5)[None,None,None,:]
r=np.sqrt(sum(v*v for v in np.ogrid[-25:25,-25:25,-25:25]))
f=np.interp(r,np.arange(psi.size)*.01,psi)[...,None]*np.sqrt(10/m)*np.array(y)[x%5]
q=np.interp(r,np.arange(s.size)*.01,s)[...,None]+f*np.cos(2*np.pi*z/5)
P=m*f*np.sin(2*np.pi*z/5)
def shift(q,j,axis):
 w=np.roll(q,-j,axis=axis)
 return w if axis!=1 else np.take_along_axis(w,(z+x*j)%5,axis=3)
def flow(q):
 v=np.tanh(q)
 return np.exp(v+.5*v**2)
def rhs(q):
 t=np.tanh(q);u=np.tanh(4*t);v=np.exp(u/2)
 L=0;B=0;J=0
 for axis in range(3):
  for k in range(-3,4):
   j=1-5*k
   c=math.prod(float((F(1,5)-p)/(k-p))for p in range(-3,4)if p!=k)/8
   L+=c*(2*q-shift(q,j,axis)-shift(q,-j,axis))
  a=(shift(q,5,axis)-q)/5
  def lap(v):return (2*v-shift(v,5,axis)-shift(v,-5,axis))/np.sqrt(300)
  b=lap(q)
  B+=a*a+b*b
  J+=(shift(v*a,-5,axis)-v*a)/5+lap(v*b)
 return L+J+v*(1-u*u)*(1-t*t)*B,np.sum(q*L+v*B)/10
def diag(q,P,e):
 h=np.fft.fft(q,axis=-1)/5;u=np.fft.fft(P,axis=-1)/5
 A=m*abs(h)**2+abs(u)**2/m;J=2*(h*u.conj()).imag
 a=A[...,1];core=r<=32
 return np.array([a.sum(),A[...,2].sum(),J[...,1].sum(),J[...,2].sum(),np.sum(a*r*r),a[r<=16].sum(),a[core].sum(),a[r<=48].sum(),J[...,1][core].sum(), A[...,2][core].sum(),e+np.sum(P*P)/10])
dt=.25
for i in range(9):
 g,e=rhs(q);p=P-(.5 if i==0 else 1)*dt*flow(q)*g
 if i in [0,8]:print(' '.join(map(str,diag(q,P if not i else .5*(P+p),e))))
 d=dt*p;P=p
 a=flow(q);b=flow(q+.5*d*a);c=flow(q+.5*d*b);g=flow(q+d*c)
 q+=d*(a+2*b+2*c+g)/6
