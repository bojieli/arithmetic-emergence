from math import sqrt,sinh,cosh,asinh,atan2
import json
from pathlib import Path
def scatter(v,a,mu,L,n):
 # x=sinh t, integrate H=E−μ E K(0,v)/r along monotone x with unit impact parameter.
 mass2=1-v*v
 def rhs(t,Y):
  y,px,py=Y;x=sinh(t);r=sqrt(x*x+y*y)
  p2=px*px+py*py;E=sqrt(mass2+p2);u=p2/E**2
  factor=cosh(t)*E/px/(1-mu/r*(1+(a-1)*(2-u)))
  force=-mu*factor*E*(1+(a-1)*u)/r**3
  return (cosh(t)*py/px,force*x,force*y)
 def add(Y,h,k):return tuple(y+h*d for y,d in zip(Y,k))
 T=asinh(L);h=2*T/n;Y=(1.,v,0.)
 for i in range(n):
  t=i*h-T
  k=rhs(t,Y);l=rhs(t+h/2,add(Y,h/2,k));m=rhs(t+h/2,add(Y,h/2,l));o=rhs(t+h,add(Y,h,m))
  Y=add(Y,h/6,[x+2*y+2*z+w for x,y,z,w in zip(k,l,m,o)])
 y,px,py=Y
 return -atan2(py,px),L*py-y*px+v
out=[]
for v in [.3,.68,.9,1.]:
 for a in [0,1,1.5,2]:
  for L,n in [(100,512),(10000,512),(10000,2048)]:
   for mu in (1e-4,1e-5):
    plus,dp=scatter(v,a,mu,L,n);minus,dm=scatter(v,a,-mu,L,n)
    obs=(plus-minus)/(2*mu);target=2*(1/v**2+a-1);err=abs(obs-target*L/sqrt(1+L*L))
    out.append(dict(v=v,a=a,L=L,n=n,mu=mu,odd=obs,target=target,error=err,impact_error=max(abs(dp),abs(dm))))
    if n==2048 and mu==1e-5:print(v,a,obs,target,err)
Path('rays.json').write_text(json.dumps(out,indent=2))
