from scipy.integrate import solve_ivp
import numpy as np
def field(t,x):
 u=np.clip(.5+(t+np.array([x,-x])-300)/150,0,1)
 f=u**3*(10+u*(-15+6*u))
 g=30*u**2*(1-u)**2/150
 return -.5*np.array([f[0]-f[1],sum(g),g[0]-g[1]])
def predict(e,h):
 def rhs(t,y):
  x,v,_=y
  b,g,p=e*field(t,x)
  return [v,-(1-v*v)*(g+v*p)/(1+b),(1+b)*np.sqrt(1-v*v)-1]
 a=solve_ivp(rhs,[0,680],[0.,0.,0.],rtol=1e-11,atol=1e-14,max_step=h,dense_output=True)
 assert a.success
 u=np.arange(480,681)
 x,v,z=a.sol(u)
 return np.array([v[-1],x[-1],1e6*np.polyfit(u,z,1)[0],z[-1]*1e6])
for e in [.004,.008]:
 a=predict(e,1)
 b=predict(e,.5)
 assert np.max(abs(a-b))<1e-5
 assert abs(a[0]/e-1)<.001
 print(e,'v, x680, late shift ppm, age difference at 680 in microtime',b)
