import math,cmath
shells=[(78,96),(210,156)]
def targets(r,w,T):
 z=[(x:=r+w*(i/400-.5),x*math.cos(math.pi*(x-r)/w)**2)for i in range(401)]
 def mean(a):
  S=sum(x*cmath.exp(1j*a*t*t) for t,x in z)
  H=sum(x*t*t*cmath.exp(1j*a*t*t)for t,x in z)
  return (H/S).imag,cmath.phase(S)
 lo=0;hi=0
 for i in range(1,301):
  hi=i/(100*r*w)
  if mean(hi)[0]>6*T:break
 else:raise ValueError(T)
 for _ in range(44):
  d=.5*(hi+lo)
  if mean(d)[0]>6*T:hi=d
  else:lo=d
 return 1/T-4*lo,mean(lo)[1]
def rms(r,w):return r*r+w*w*(1./12.-5./(8*math.pi**2))
if __name__=='__main__':
 for T in [480,560,600,640]:
  try:
   (a,t),(b,u)=[targets(*z,T)for z in shells];s,v=[rms(*z)for z in shells]
   print(T,a,b,t-u,(a*a*s+b*b*v)/8)
  except Exception as e:print(e)
