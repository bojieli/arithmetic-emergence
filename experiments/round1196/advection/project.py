import sys
sys.path.insert(0,'../../round1186/shape')
from predict import *
from scipy.special import roots_hermitenorm,roots_laguerre
def profile(r,n):
 x,u=roots_hermitenorm(n);y,w=roots_laguerre(n)
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 Z=W/g if r in (1194,1185) else W
 k=m/2+x[:,None]/Z;pr=np.sqrt(2*y)[None,:]/W
 o=np.sqrt(m*m+k*k+pr*pr)
 d=g*m+(v*x[:,None]/Z if r in (1185,1195) else 0.)
 c=u[:,None]*w[None,:]/np.sqrt(2*np.pi)*.5*(1+d/o)
 p=g*(k-v*o)
 a=c.sum();q=(p*c).sum()/a
 return np.array([a,np.sqrt(2*a/(c*pr*pr).sum()),1/np.sqrt((c*p*p).sum()/a-q*q),q])
base={1194:1185,1195:1182}
def shape(r):
 ref=base[r]
 a=profile(r,64);b=profile(ref,64)
 np.testing.assert_allclose(a,profile(r,40),rtol=1e-11)
 A,wr,wz=a[:3]/b[:3]
 return A,W*wr,(W if r==1194 else g*W)*wz
if __name__=='__main__':
 for r in base:
  print(r,profile(r,64),base[r],profile(base[r],64),shape(r))
