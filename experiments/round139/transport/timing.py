from score import *
from bisect import bisect_left
from itertools import accumulate
import sys
def angle(r):
 return list(accumulate((-math.remainder(y[8]-x[8],math.tau)for x,y in zip(r,r[1:])),initial=0))
def age(v,h):
 j=max(1,bisect_left(v,h))
 if j==len(v) or h<0:return float('nan')
 return .1*(j-1+(h-v[j-1])/(v[j]-v[j-1]))
def clock(r,rest):
 eta=1+.04*(.2*math.log(84.79318771573914)-.8)
 c=(1+1/eta)/2*math.sqrt((1+eta**2)/2*(1+.20890894205034952))
 v=[(y[4]-x[4])/.1/c for x,y in zip(r,r[1:])]
 tau=list(accumulate((.1*math.sqrt(1-b*b) if abs(b)<1 else float('nan') for b in v),initial=0))
 t=[age(rest,h)for h in angle(r)]
 return v,tau,t
def scoring(rows):
 rest=angle(next(r for j,r in rows if j[4]==0 and j[2:4]==[-1,-1]))
 print('smallest rest increment',min(y-x for x,y in zip(rest,rest[1:])))
 assert all(x<y for x,y in zip(rest,rest[1:]))
 for j,r in rows:
  _,q,a,b,s,l,g,_,_=j
  target=q*a*b%5 if min(a,b)>=0 and g else 5
  v,tau,t=clock(r,rest)
  tr=[first([detect(x,i)for x in r],3)for i in range(3)]
  n=tr[0][0]
  def err(n):
   if not all(math.isfinite(u)for u in t[:n+1]+tau[:n+1]):return float('nan')
   return max(abs(x-y)for x,y in zip(t[:n+1],tau[:n+1]))/tau[n]*100
  print(a,b,s,g,target,tr,'v %.4f..%.4f enclosed %.3f %.3f err %.4f%% at 20 %.4f%% monotone %s'%(min(v),max(v),*r[n][6:8],err(n)if n>0 else -1,err(200),all(x<y for x,y in zip(angle(r),angle(r)[1:]))))
if __name__=='__main__':scoring(json.load(open(sys.argv[1]+'.json')))
