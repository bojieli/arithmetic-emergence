from spectra import *
from numpy.polynomial import Polynomial
def series(mu,h,m,N=4):
 x=Polynomial([0,1])
 # Taylor coefficients from w^2=m^2+2B(1-cos(kh))/h^2
 y=[np.hypot(m,2*c*np.sin(mu*h/2)/h)]
 import math
 for n in range(1,N+1):
  z=-2*B*h**(n-2)*np.cos(mu*h+n*np.pi/2)/math.factorial(n)
  y.append((z-sum(y[i]*y[n-i] for i in range(1,n)))/(2*y[0]))
 return np.array(y)
def projected(kind,K,N):
 j=4;W=12;z=np.load(path(j,4,W,kind));h=2.**-j
 q=z['q'];kindex=K-1;u,p=z['z'][:,kindex];n=len(u)
 k=2*np.pi*fftfreq(n,h);m=mass(K)
 w=np.hypot(m,2*c*np.sin(k*h/2)/h)
 f=(fft(np.fft.ifftshift(u))+1j*fft(np.fft.ifftshift(p))/w)/(2*n)
 d=abs(f*w)**2;mu=k@d/d.sum()
 good=abs(f)>max(abs(f))*1e-12;k=k[good];w=w[good];f=f[good]
 ix=512 if kind else 0
 co=series(mu,h,m)
 if N=='plane':
  a=phase(field(q,K));a[ix:]=a[ix]+co[0]*(t[ix:]-t[ix])-mu*(q[ix:,1]-q[ix,1])
  return a,1.,mu
 if N!='full':w=Polynomial(co[:N+1])(k-mu)
 z=np.exp(1j*(q[ix:,1,None]*k-(t[ix:,None]-128)*w))@f
 a=phase(field(q,K))
 a[ix:]=a[ix]-np.unwrap(np.angle(z/field(q,K)[ix]))
 return a,min(abs(z)),mu
if __name__=='__main__':
 obs=[]
 for N in ['plane',0,1,2,3,4,'full']:
  R=[projected(0,k,N) for k in (1,2)]
  for kind in [1,2]:
   r,q=observed(4,4,12,kind)
   V=[projected(kind,k,N) for k in (1,2)]
   p=[(x[0],y[0]) for x,y in zip(R,V)]
   m=measure(r,q,208,p=p)
   obs.append(dict(kind=kind,order=N,minamp=min(u[1] for u in R+V),k1=V[0][2],k2=V[1][2],**{w:m[w] for w in ['first','second','gap','bad']}))
 save('dispersion',obs)
