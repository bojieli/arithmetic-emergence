"""Free Gaussian controls using exact cylindrical FD spectrum, 8-point interpolation and both frequency signs."""
from spectrum import radial
from scipy.special import roots_legendre
import numpy as np
t=np.arange(8001)
def sample(v,h,dt,n=1000,N=360,width=70,m=.4156269377774534):
 G=1/np.sqrt(1-v*v);w=G*m;k=v*w;W=width/G
 rv,rp=radial(h,n,width)
 u,b=roots_legendre(N)
 z=k+u*8/W
 wz=8*b*np.exp(-.5*(8*u)**2)/np.sqrt(2*np.pi)
 x=np.sin(h*z/2)**2
 D=z*z if h==0 else 4*x*(1+x/3)/h**2
 Om=np.sqrt(m*m+D[None,:]+rv[:,None])
 H=2/dt*np.arcsin(.5*dt*Om) if dt else Om
 X=(w+v*(z-k))/(np.sin(H*dt)/dt if dt else H)
 A=(1+X)*wz[None,:]/2
 B=(1-X)*wz[None,:]/2
 # z-grid fractional offset adjustment for the exact eight-point detector
 p=np.ones((10,N),complex)
 if h!=0:
  for i in range(10):
   f=(v*i/h)%1
   p[i]=sum(np.prod([(f-j)/(l-j) for j in range(-3,5) if j!=l])*np.exp(1j*h*z*(l-f)) for l in range(-3,5))
  assert abs(10*v/h-round(10*v/h))<1e-10
  print('interpolation defect',np.max(abs(p-1)))
 a=np.exp(1j*(v*z-H));b=np.exp(1j*(v*z+H))
 P=A.astype(complex);Q=B.astype(complex)
 q=np.empty((3,len(t)),complex)
 tmp=np.empty_like(P)
 for i in t:
  np.add(P,Q,out=tmp)
  q[:,i]=rp@(tmp@p[i%10])
  P*=a;Q*=b
 return q*(.009208151015845567/2)
