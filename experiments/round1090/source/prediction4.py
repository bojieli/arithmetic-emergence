import numpy as np
from scipy.special import eval_genlaguerre
mu=.172745751406263
Q=11.35/(4*np.pi)
l=np.sqrt(4.5**2+mu*Q**2)-.5
dt=.2
r=np.arange(1,7)*40
v=[]
for j in [0,1,2]:
 n=l+1+j
 y=2*r*mu*Q/n
 x=y**(l+1)*np.exp(-y/2)*eval_genlaguerre(j,2*l+1,y)
 omega=2/dt*np.arcsin(dt/2*np.sqrt(mu-(mu*Q/n)**2));v.append(omega)
 print(n,omega,x/x[2])
print('periods',2*np.pi/np.diff(v))
