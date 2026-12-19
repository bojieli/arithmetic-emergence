from calc import *
from scipy.integrate import simpson
W=70.;R=10.
def prediction(T):
 s=np.linspace(0,T,20001)
 D=1+1j*s/(m*W**2)
 g=1/D+2*(1/D).real
 H=1+1j*(T-s)*g/(m*W**2)
 B=.009208151015845567/2*D**(-1.5)
 end=B[-1]*np.exp(-.5*(R/W)**2/D[-1])
 k=B*abs(B)**2*H**(-1.5)*np.exp(-.5*(R/W)**2*g/H)
 return (simpson(k,x=s)/end).real*m/2
for T in [1000,8000]:
 base=prediction(T)
 for d in [16,8,4,2,1]:
  def readphase(u):
   v=np.fromfile(f'data/u{u}d{d}.bin',complex)
   assert len(v)==80101
   return -np.unwrap(np.angle(v))[T*10]
  for u in [.125,.625,1]:
   pred=base*(C(u)-C(0))/(d*d)
   actual=readphase(u)-readphase(0)
   print(T,d,u,pred,actual,actual/pred)
