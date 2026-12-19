import numpy as np,math
mass=np.array([.4156269377774534,.3594356706798569])
def velocity(q):
 v=np.zeros_like(q[8:-8])
 for k in range(1,9):
  v+=2*(-1)**(k+1)*math.comb(16,8+k)/(k*math.comb(16,8))*(q[8+k:len(q)-8+k]-q[8-k:len(q)-8-k])
 return v
def measure(q,v):
 z=q[8:-8]-1j*v/mass
 step=np.angle(z[1:]*z[:-1].conj())
 assert step.min()>0 and step.max()<np.pi and (abs(z)/abs(z[:1])).min()>.05
 phase=np.unwrap(np.angle(z),axis=0)
 return z,phase
def diff(y):return (y[2400:]-y[:-2400])/1200
