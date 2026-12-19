import json,math
from blind import weights,delta
K=sum(weights())*.01/8
def radius(r,t):
 mags=[r[k] for k in ['a0','b1','v']]
 gaps=[x-y for x,y in zip(mags,[1e-6,1e-6,t])]
 if r['answer']==None:return max(0,-min(gaps))/K
 if min(gaps)<=0:return 0
 m=(.5-abs((r['phase']-2*r['answer']+2.5)%5-2.5))*delta/2
 if m<=0:return 0
 lo=0;hi=min(gaps)
 for _ in range(55):
  u=(lo+hi)/2
  if sum(math.asin(u/x)for x in mags)<m:lo=u
  else:hi=u
 return lo/K
print('max gain per projected coefficient',K)
rows=json.load(open('results.json'))
for method in dict.fromkeys(r['method'] for r in rows):
 for t in [1e-12,1e-10]:
  v=[r for r in rows if r['method']==method]
  print(method,t,*[min(radius(r,t)for r in v if (r['answer']==None)==null)for null in (False,True)])
