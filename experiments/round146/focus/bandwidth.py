from math import *
from cmath import exp
import json
L=120
h=.025
N=4800
def count(R):
 return sum(2*isqrt(a)+1 for i in range(-R//5,R//5+1) for j in range(-R//5,R//5+1) if (a:=R*R-25*(i*i+j*j))>=0)
tile=count(160)
p=.20890894205034952
r=1+.04*(.2*log(84.79318771573914)-.8)
H=((1+1/r)/2)**2
c=sqrt(H*(1+r*r)/2*(1+p))
mass=sqrt(H*(1+r*r)*.5*p*(5-sqrt(5))/2)
D=dict(sites=tile,upper={m:(2*m+1)**3*tile/((L/.125)**2*N) for m in range(5,9)})
for k in (0,.1):
 om=hypot(mass,c*k)
 vel=c*c*k/om
 b=-om**3/(30*c*mass**2)
 f=[]
 for l in range(-1100,1101):
  y=l*h+30*vel
  f.append(cos(pi*y/36)**2*exp(1j*(k*y+.5*b*y*y)) if abs(y)<18 else 0j)
 for _ in range(24):f=[sum(f[j:j+5])*.2 for j in range(len(f)-4)]
 allw=N*sum(abs(x)**2 for x in f)
 power=[abs(sum(v*exp(-2j*pi*j*m/N) for j,v in enumerate(f)))**2 for m in range(-36,37)]
 D[k]={m:sum(power[36-m:37+m])/allw for m in (6,12,24,36)}
print(json.dumps(D,indent=2))
