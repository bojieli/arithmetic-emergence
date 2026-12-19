from run import *
import math,cmath,sys
from collections import Counter
delta=math.tau/5
def score(r,e,off,sub,w):
 def sig(t,j):
  z=complex(*r[t][j:j+2])
  if sub:z-=complex(*e[t][j:j+2])
  return z/r[t][j+2] if r[t][j+2]>=1e-6 else 0j
 def label(z):
  return 3*round(cmath.phase(z*z)/delta)%5 if abs(z)>1e-12 else 5
 def unanimous(a):
  return a[0]if len(set(a))==1 else 5
 s=[[sig(t,j)for j in range(off,off+15,5)]for t in range(161)]
 d=[[label(z)for z in y]for y in s]
 u=list(map(unanimous,d))
 triple=[unanimous(u[t-2:t+1])if t>=3 else 5 for t in range(161)]
 def grade(a,b):
  def count(y):
   return [sum(z!=5 for z in y),sum(z!=5 and z!=w for z in y)]
  h=triple[a:b]
  return dict(single=count([x for y in d[a:b]for x in y]),one=count(u[a:b]),triple=count(h),first=next(([340+t,z]for t,z in enumerate(h,a)if z!=5),None),last=next(([340+t,triple[t]]for t in reversed(range(a,b))if triple[t]!=5),None),peak=max(min(map(abs,y))for y in s[a:b]),floor=min(min(map(abs,y))for y in s[a:b]),maxone=max(max(map(abs,y))for y in s[a:b]),hist=dict(Counter(h)))
 return [grade(1,60),grade(60,161)]
res=[]
for i,mask in enumerate(masks):
 def load(k):
  return json.load(gzip.open(f'm{i}_{k:02d}.gz'))
 if len(sys.argv)>1 and not Path(f'm{i}_06.gz').exists():continue
 e=load(6)
 for k in (range(13)if i!=5 else [3,6]):
  if len(sys.argv)>1 and not Path(f'm{i}_{k:02d}.gz').exists():continue
  r=load(k)
  a,b,g,*_=jobs[k]
  w=a*b%5 if a>=0 and b>=0 and g else 5
  assert not any(x[j]for x in r for j in range(14,40,5))
  z=dict(mask=i,job=k,w=w,share=r[0][2]/46.16612008205734,drift=max(abs(x[2]/r[0][2]-1)for x in r),center=score(r,e,10,False,w),origin=score(r,e,25,False,w),corrected=score(r,e,25,True,w))
  res.append(z)
  def show(p):
   return ' '.join('%d/%d@%.2g'%(*m['triple'],m['peak']*1e12)for m in p)
  print(i,k,w,round(z['share'],3),*(show(z[s])for s in ('center','origin','corrected')))
Path('scores.json').write_text(json.dumps(res,indent=1))
