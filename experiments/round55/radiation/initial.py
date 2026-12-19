import math
import subprocess,tempfile,functools
B=math.tau/5
q=[1.]*5
for j in range(200):
 y=[(4+2*math.cos(B*i))*q[i]+q[(i+1)%5]+q[(i-1)%5] for i in range(5)]
 lam=8-y[0]
 q=[w/y[0] for w in y]
F=math.sqrt(1.1+.25*lam)
@functools.lru_cache(None)
def initial(v,count=1000):
 delta=25./count
 E=P=0
 kind=int(v//10)
 K=v%10
 for l in range(-count,count+1):
  u=delta*l
  A=math.exp(-.05*u*u)
  x=[]
  for i in range(25):
   p=B*(i%5)
   z=.01*q[i//5]
   if kind==0:
    U=1+z*math.cos(p)
    V=-z*F*math.sin(p)+K*.1*u
    D=0.
   elif kind==1:
    U=K*u+z*math.cos(p)
    V=-math.sqrt(1.2)-z*F*math.sin(p)
    D=K
   else:
    ang=-K*u
    U=math.cos(ang)+z*math.cos(p+ang)
    V=-math.sqrt(1.1)*math.sin(ang)-z*F*math.sin(p+ang)
    D=K*(math.sin(ang)+z*math.sin(p+ang))
   U,V,D=A*U,A*V,A*(D-.1*u*U)
   x.append(U)
   E+=.5*(V**2+D**2+U**2*(1.1-.1*math.log(max(1e-100,U*U))))
   P-=V*D
  for i in range(25):
   j=i//5
   E+=.125*((x[i]-x[(i+5)%25])**2+(x[i]-x[5*j+(i+j)%5])**2)
 return E*delta/25,P/E
