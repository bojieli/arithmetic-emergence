import numpy as np
mu=.172745751406263
E=11.35;Q=E/(4*np.pi)
n=np.arange(4,9)
dt=.2
base=lambda w:2/dt*np.arcsin(w*dt/2)
for tag,degrees in [('lead',n),('squared',n+np.sqrt(3.5**2+mu*Q**2)-3.5)]:
 omega=base(np.sqrt(mu-mu**2*Q**2/degrees**2))
 print(tag,'Q',Q,'omega',omega,'splittings',np.diff(omega),'periods',2*np.pi/np.diff(omega))
 print('threshold',base(np.sqrt(mu)))
