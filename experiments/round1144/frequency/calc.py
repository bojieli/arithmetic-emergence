from pathlib import Path
import numpy as np
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
phi=(np.sqrt(5)+1)/2
def C(u):
 r=phi**2*(1-u)+u/phi**2
 return (2+4*r)/(4-r)
def read(f):
 x=np.fromfile(f,np.complex128)[:80001]
 assert len(x)==80001
 return -np.unwrap(np.angle(x)),m/2*np.trapezoid(abs(x)**2,dx=.1)
if __name__=='__main__':
 p,a=read('../../round1121/plateau/data/f_1_0.05_0_0.bin')
 print('m, integral, C0',m,a,C(0))
 for u in [.25,.5,.75,1]:
  n='m' if u==1 else 'u'+str(u)[1:]
  q,b=read('../../round1127/similarity/data/'+n+'_1_0.05_0_0.bin')
  d=q[-1]-p[-1]
  print(u,C(u),d,(C(u)-C(0))*a,C(u)*b-C(0)*a,d/((C(u)-C(0))*a))
