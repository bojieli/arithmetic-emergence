import math,json
from array import array
from math import tau,cos
from functools import cache
from eig import solve,put
K=.20890894205034952;k=K/64;J=1+K-k
@cache
def plane(R,sign):
 vals=[]
 for q in range(R):
  for y in range(12):
   a=array('d',[0.])*(2*12**2)
   for x in range(12):
    for j,c in ((1,k),(5,J)):
     put(a,12,x,x,c*(4-2*cos(tau*j*(y/12+q*x/R))))
     for d in (j,-j):
      z,t=divmod(x+d,12)
      put(a,12,x,t,-c*(sign if z else 1))
   vals.extend(solve(a,12)[0])
 return vals
def bands(r,w,b):
 for sign in [1,-1]:
  for j in range(w):
   p=tau*(j+(.5 if sign<0 and b else 0))/w
   v=2*(k*(1-cos(p))+J*(1-cos(5*p)))
   for a in plane(r,sign):yield max(0.,a+v)
if __name__=='__main__':
 keys=json.load(open('../../round227/joint/new-key.json'))
 for m,q,w,b,g in keys:
  r=m//math.gcd(q,m)
  print(r,w,b,*bands(r,w,b))
