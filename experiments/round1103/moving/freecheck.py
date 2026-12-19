"""Independent continuum Gaussian propagation using radial and axial Fourier quadrature."""
import numpy as np
from scipy.special import roots_legendre,j0
from score import m
def sample(v,N,time_step=0.):
 gamma=1/np.sqrt(1-v*v)
 W=70;A=.009208151015845567
 k=m*v*gamma;w=m*gamma
 r=np.arange(0,8001,20)
 a,b=roots_legendre(N)
 z=(a*8/W+k)[None,:]
 zweight=b*8*np.exp(-.5*(a*8)**2)/np.sqrt(2*np.pi)
 u,wg=roots_legendre(min(N,160))
 u=((u+1.)*20.)[:,None]
 s=2*u/W**2
 wgt=(wg*20)[:,None]*np.exp(-u)*j0(10*np.sqrt(s))*zweight[None,:]
 Omega=np.sqrt(s+z*z+m*m)
 H=Omega if not time_step else 2/time_step*np.arcsin(time_step*.5*Omega)
 X=(w+v*(z-k))/(Omega if not time_step else np.sin(time_step*H)/time_step)
 pos=(wgt*(1+X)*.5).ravel()
 neg=(wgt*(1-X)*.5).ravel()
 q=[]
 for t in r:
  q.append(A*.5*(np.exp(1j*t*(v*z-H)).ravel()@pos+np.exp(1j*t*(v*z+H)).ravel()@neg))
 q=np.array(q)
 ph=-np.unwrap(np.angle(q*np.exp(1j*m/gamma*r)))+m/gamma*r
 return np.polyfit(r[100:],ph[100:],1)[0],q
if __name__=='__main__':
 for n in [220,360,480]:
  for step in (0,.1):
   rest,x=sample(0,n,step);moving,y=sample(.2,n,step)
   print(n,step,'slope rest and moving',rest,moving,'ppm',1e6*(moving/rest/np.sqrt(.96)-1))
   for tag,z in [('freer',x),('freem',y)]:
    d=np.load('compact/'+tag+'.npz')['nominal'][::20]
    actual=d[:,0]+1j*d[:,1]
    print('relative RMS field discrepancy',tag,np.linalg.norm(actual-z)/np.linalg.norm(z),'final ratio',actual[-1]/z[-1])
