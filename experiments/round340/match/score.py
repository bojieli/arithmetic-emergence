from statistics import median
from math import isfinite
r=[list(map(float,x.split()))for x in open('speed.txt')]
assert len(r)==1632 and all(isfinite(t)for row in r for t in row)
print('max energy mismatch, min denominator, continuum residual',max(x[5]for x in r),min(x[6]for x in r),max(x[13]for x in r))
for o in (4,6):
 for j in (0,1,2):
  for kind in range(3):
   a=[[x for x in r if x[:3]==[o,n,kind]and x[4]==j]for n in (4,8,16,32)]
   def m(i):return [median(t[i]for t in b)for b in a]
   rates=[m(i)[-2]/m(i)[-1]for i in (7,8,9,12,14)]
   print(o,j,kind,*['%.4g'%z for z in [m(i)[-1]for i in (7,8,9,12,14)]],'rates',*[round(v,2)for v in rates])
   assert min(rates[:3]+[rates[-1]])>(12 if o==4 else 40)
   if j:assert rates[-2]>(12 if o==4 else 40)
assert max(x[5]for x in r)<1e-12 and min(x[6]for x in r)>1e-5
