from fractions import Fraction as F
from math import isqrt
def log_upper(x):
 assert x>=1
 j=0
 while x>2:x/=2;j+=1
 u=(x-1)/(x+1)
 y=j*F('.69314718056')+2*sum(u**(2*i+1)/(2*i+1)for i in range(11))+2*u**23/(23*(1-u*u))
 return F(int(y*10**11)+1,10**11)
def root_upper(x):
 return F(isqrt(int(x*10**22))+1,10**11)
# log(2) via same series with no scaling
u=F(1,3)
assert 2*sum(u**(2*i+1)/(2*i+1)for i in range(11))+2*u**23/(23*(1-u*u))<F('.69314718056')
# For all charged spectral values Y>=kappa>.2089. z'(lambda)<0 up to 13.
assert F('.2089')-F('.00334')*F('.2089')**2-F('.00004')*F('.2089')**4>F('.2087')
u=F('.2087')/25
assert u*(2-u)**2*(4-u)>F('.36')**2
G={}
for name in ['patches.txt','controls.txt']:
 for line in open(name):
  a=line.split();sub,seed,*p=map(int,a[:5]);z=tuple(map(F,a[5:]))
  G.setdefault((sub,seed),{})[tuple(p)]=z
def dot(a,b):return sum(x*y for x,y in zip(a,b))
print('sub seed Q lower_V upper_Y upper_H margin peak_floor')
assert len(G)==20
for (sub,seed),D in G.items():
 assert len(D)==27
 q=[dot(z,z)for z in D.values()];Q=sum(q)
 pot=2*sum(y-4*log_upper(1+y/4)for y in q)/Q
 c=[F(49,18),F(-3,2),F(3,20),F(-1,90)]
 k=F('.208909')
 Y=6*k
 for i in range(3):
  for p,u in D.items():
   Y+=(1+k)*sum(c[abs(j)]*dot(u,D.get(tuple(x+j*(i==m)for m,x in enumerate(p)),(0,0)))for j in range(-3,4))/Q
 upper=root_upper(F('16.001')*Y)/5-pot
 gap=F('.36')-upper
 print(sub,seed,*['%.10g'%float(y)for y in (Q,pot,Y,upper,gap,4*gap if gap>0 else 0)])
 if sub>0:assert gap>F('.043')
