from bound import bound
from leading import *
from fractions import Fraction as F
from math import log,sqrt
def check():
 bound()
 walks=Counter()
 for m in range(6):
  for steps in product(((1,0),(0,1),(-1,0),(0,-1)),repeat=m):
   x=y=0;z=[0]*5
   for i,j in steps:z[x]+=j;x=(x+i)%5;y=(y+j)%5
   if x or y:continue
   z=tuple(q%5 for q in z)
   assert z in [(0,0,0,0,0),(4,1,0,0,0),(1,4,0,0,0),(4,0,0,0,1),(1,0,0,0,4)]
   walks[m,z]+=1
 print('closed projected paths',dict(walks))
 # For each shortest combination, certify all possible low-label count patterns.
 lo=F('.95616');hi=F('1.04474');e=F('.05')
 assert (2*lo-e)/(2*hi+e)>F('.75') and e/(2*lo-e)<F('.2')
 assert (hi+e)/(2*lo-e)<F('.75')
 assert (hi-lo+e)/(2*lo-hi-e)<F('.75')
 assert lo-e>F('.2')*(hi-lo+e)
 counts=Counter()
 for tag in tags:
  if not int(tag[1]) or not int(tag[-1]):continue
  patterns=[]
  for s in (1,-1):
   a,b,d=[int(tag[q]) for q in [s,-s,2*s]]
   v=Counter(z%5 for z in [-a,2*a,b,d])
   pattern=tuple(sorted(v[i] for i in range(5) if i not in (0,a)))
   assert pattern in [(0,1,1),(0,1,2),(0,1,3),(0,2,2),(1,1,1),(1,1,2)]
   if pattern==(1,1,1):assert abs(v[0]-v[a])==1
   patterns.append(pattern)
  pair=all(t in [(0,1,1),(0,2,2)] for t in patterns)
  extra=len(set(tag[:3]))==3
  assert (pair and extra)==affine(tag)
  counts[pair,extra]+=1
 print('pair potential, third detector',dict(counts))
 # Three-step transfer to (2,1). The fourth factor can be diagonal.
 a=F('.9912');u=F('1.011');z=F('.0022');r=F('.04')*F('.209')
 defect=3*z*u**2*(F('7.016')+4*F('.0001'))
 L=a**3*(F('6.984')-4*F('.291'))-defect
 U=u**3*(F('7.016')-4*F('.289'))+defect
 E=(4*4*z*u**3+F('.05'))*r
 print('third site single weight',float(L),float(U),'difference allowance',float(E))
 print('gap fractions',float((L-E)/(U+E)),float((2*U-L+E)/(2*L-E)))
 assert (L-E)/(U+E)>F('.75')
 assert (2*U-L+E)/(2*L-E)<F('.75')
def D(d,N=65):
 x=.04*(1+.20890894205034952)
 r=.04*.20890894205034952/d**2
 f=[1.968+.008*log(q)-6*x for q in [84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914]]
 f[0]-=1.
 c2=sum(f[i]*f[j] for i in range(4) for j in range(i))-3
 return (c2+(72 if N==10 else 36)*(x-r)**2)/r**2+22
if __name__=='__main__':
 check()
 l=1.;h=2.
 for i in range(60):
  m=(l+h)/2
  if D(m)<2*(D(1)+1):l=m
  else:h=m
 print('continuous root',l,h,D(l),2*(D(1)+1))
 print('integer discrepancy in target rho4 units',abs(2-D(19)/(D(16)+1)))
