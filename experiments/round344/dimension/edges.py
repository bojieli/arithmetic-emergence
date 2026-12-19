from study import *
from bisect import bisect_right,bisect_left
def angular(law,x):return acos(z(law(x)))
def count(levels,limit,d):
 # Count sums of nonnegative defects below a threshold.
 v=levels[:bisect_right(levels,limit)]
 if d==2:return sum(bisect_right(v,limit-x) for x in v)
 sums=sorted(x+y for x in v for y in v if x+y<=limit)
 other=sums if d==4 else v
 return sum(bisect_right(sums,limit-x) for x in other)
def test(d,n,N,fold,law):
 x=d*y(pi,n)
 hi=r if fold else x
 theta=angular(law,hi)
 v=[y(pi*i/N,n) for i in range(N+1)]
 v+=v[1:-1]
 assert len(v)==2*N and max(v)==v[N]
 if fold:
  sums=sorted(a+b for a in v for b in v)
 else:
  defects=sorted(v[N]-x for x in v)
 probs=[]
 for delta in ([1.6e-5,4e-6,1e-6] if not fold else [1.6e-4,4e-5,1e-5]):
  target=theta-delta
  low=root(lambda t:target-angular(law,t),0,hi)
  if fold:
   top=root(lambda t:angular(law,t)-target,hi,x)
   total=sum(bisect_right(sums,top-a)-bisect_left(sums,low-a) for a in v)
  else:
   total=count(defects,x-low,d)
  probs.append(total/(2*N)**d)
 slopes=[log(probs[j]/probs[j+1])/log(4) for j in [0,1]]
 print('D n N law peakθ shares slopes', d,n,N,law.__name__,round(theta,7),*(format(p,'.6g') for p in probs+slopes),flush=True)
 assert abs(slopes[-1]-(.5 if fold else d/2))<.08
if __name__=='__main__':
 for n in (1,4):
  for N in (500,1000):
   test(3,n,N,True,f)
  for N in (50000,200000):
   test(2,n,N,False,f)
   for d in (2,3,4):test(d,n,N,False,poly)
