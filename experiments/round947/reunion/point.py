from scipy.integrate import solve_ivp
import numpy as np
def edge(t,x):
 u=np.clip(.5+(t+np.array([x,-x])-300)/120,0,1)
 f=u**3*(10+u*(-15+6*u))
 g=30*u**2*(1-u)**2/120
 return -.5*np.array([f[0]-f[1],sum(g),g[0]-g[1]])
def field(t,x):return edge(t+60,x)-2*edge(t-150,x)+edge(t-360,x)
def predict(e,h):
 def rhs(t,y):
  x,v,_=y
  b,g,p=e*field(t,x)
  return [v,-(1-v*v)*(g+v*p)/(1+b),(1+b)*np.sqrt(1-v*v)-1]
 a=solve_ivp(rhs,[0,960],[0.,0.,0.],rtol=1e-11,atol=1e-14,max_step=h,dense_output=True)
 assert a.success
 u=np.arange(800,961)
 x,v,z=a.sol(u)
 return np.array([a.sol(450)[0],v[-1],x[-1],1e6*np.polyfit(u,z,1)[0],z[-1]*1e6])
for e in [.004,.008]:
 a=predict(e,1)
 b=predict(e,.5)
 assert np.max(abs(a-b))<1e-5
 assert abs(a[1])<1e-4
 print(e,'x450, v, x960, late shift ppm, age difference at 960 in microtime',b)
