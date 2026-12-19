from theorem import *
from math import log
def checkproof():
 check()
 K0=.20890894205034952
 a=1.968+.008*log(84.79318771573914)
 b=1.968+.008*log(35.209983648649875)
 factors=[a-1,b,b,a]
 c2=sum(z*y for i,z in enumerate(factors) for y in factors[i+1:])-3
 c3=sum(factors)
 B=.04*(8*K0+4)
 print('coefficient c2,c3, norm bound, lower',c2,c3,B,c2-3*c3*B-6*B*B)
 assert c2-3*c3*B-6*B*B>9
 for d in [1,2,4,8,16,32]:
  u=.04*K0/d**2
  print(d,'rho² rho⁴ safe absolute error',u*u,u**4,u**4/(4+10*u*u))
 for label in tags:
  accepted=True
  for h in (-1,1):
   a,b,d=[int(label[q]) for q in (h,-h,2*h)]
   if a==0:accepted=False;continue
   v=Counter(z%5 for z in [-a,2*a,b,d])
   off=sorted(v[x] for x in range(5) if x not in [0,a])
   accepted&=(off[1]-off[0]==off[2]-off[0]==2)
   if label=='01001':assert off==[0,1,1]
  assert accepted==affine(label)
 print('exact all cases passed')
if __name__=='__main__':checkproof()
