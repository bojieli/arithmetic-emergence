from statistics import median as med
from math import isfinite,hypot
def data(file,count):
 a=[list(map(float,x.split()))for x in open(file+'.txt')]
 assert len(a)==count and all(isfinite(t)for r in a for t in r)
 return a
def col(rows,i):return [r[i]for r in rows]
e=data('emit',192);f=data('finite',96)
assert max(col(e,2))<1e-12 and max(col(e,4))<1e-8
print('balance, gap, paired tensor discrepancy',max(col(e,2)),min(col(e,3)),max(col(e,4)))
last=1
for n in (4,8,16,32,64,0):
 b=[r for r in e if r[1]==n];c=[r for r in f if r[1]==n]
 s=med(col(b,5))
 print('emission',n,s,med(col(b,6)),med(col(b,7)),med(col(c,5))if c else '-')
 assert last>3.5*s and med(col(b,6))>.01 and max(col(b,7))>.01
 last=s
a=data('soft',384)
for n in (4,16,0):
 for t in (.04,.01,.0025,.000625):
  b=[x for x in a if x[1]==n and x[2]==t]
  err=med(col(b,9))
  print('soft',n,t,err,med(col(b,10)),med(col(b,12)))
  if t==.000625:assert last>3*err
  last=err
for fn in ('moving','denom','stable'):
 b=[r for r in data(fn,90)if r[2]==1e-7]
 print(fn,max(col(b,6)))
 if fn=='stable':assert max(col(b,6))<1e-4
a=data('weights',245)
for n in (4,8,16,32,64):
 b=[r for r in a if r[1]==n and r[0]]
 v=[med(col(b,i))for i in range(2,6)]
 print('weight',n,*v,v[0]/v[1],sum(x[3]<x[2]for x in b))
 if n>4:assert last/v[1]>14
 last=v[1]
a=data('verify',15)
print('full comparison',max(col(a,4)))
assert max(col(a,4))<1e-4
for n in (4,16,64):
 b=[r for r in f if r[1]==n]
 print('common normalization',n,*(med(col(b,i))for i in (12,13,14)),sum(r[14]<1 for r in b))
