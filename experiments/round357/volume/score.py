from math import *
from functools import lru_cache
from statistics import mean
from collections import Counter
@lru_cache(None)
def beta(a,b,i,w):
 # F(x) = P[Binomial(a+b-1,x)>=a]. Count with integers over w^n.
 n=a+b-1
 def tot(j):
  if j==0:return 0
  if j==w:return w**n
  # smaller number of summands, recurrence at fixed common denominator
  k,r=(a,j) if a<=b else (b,w-j)
  term=(w-r)**n
  s=term
  for z in range(1,k):
   term=term*(n-z+1)*r//(z*(w-r))
   s+=term
  return w**n-s if a<=b else s
 num=tot(i+1)-tot(i)
 return log(num)-n*log(w)
@lru_cache(None)
def maximum(m,i,w):
 # exact union probability for max > t/m
 def tail(t):
  if t<=1:return m**(m-1)
  return sum((-1)**(j+1)*comb(m,j)*(m-j*t)**(m-1)for j in range(1,m//t+1))
 return log(tail(i*w)-tail((i+1)*w))-(m-1)*log(m)
def compute(n,d,r,w=100,k=2):
 a,x,p=r
 m=n//5
 return beta(m,n-m,int(a*w),w),maximum(m,int(x/k),k),beta(d,n-m-d,int(p*w),w)
for l in (10,20,30):
 n=l**3
 rows=[list(map(float,s.split())) for s in open('data%d.txt'%l)]
 assert len(rows)==2360
 d=int(rows[0][5]);assert d==(100 if l==10 else 2700)
 null=[r[6:9] for r in rows if r[2]==2]
 for j in range(3):
  c=Counter(int(r[j]/2) if j==1 else int(r[j]*100)for r in null)
  z=c.most_common(1)[0][0]
  lp=compute(n,d,next(r for r in null if (int(r[j]/2) if j==1 else int(r[j]*100))==z))[j]
  p=exp(lp)
  print('calibration L channel bin count expected z',l,j,z,c[z],round(2000*p,2),round((c[z]-2000*p)/sqrt(2000*p*(1-p)),3))
 print('L filter g t mean_peak mean_Bslow joint_count mean_delta_logvolume_per_site Apeak_contribution Bslow_contribution Aweight_contribution range_delta')
 for f in (0,1):
  for g in (0,.5,-.5):
   R=[[r[6:9]for r in rows if r[1]==seed and r[2]==f and r[3]==g] for seed in range(71,83)]
   assert all(len(a)==5 for a in R)
   for t in range(5):
    comps=[[(b-c)/n for b,c in zip(compute(n,d,a[t]),compute(n,d,a[0]))]for a in R]
    v=list(map(sum,comps))
    print(l,f,g,40*t,*[round(mean(a[t][j]for a in R),5)for j in [1,2]],sum(b>.05 and a[t][1]>a[0][1]+5 for a,b in zip(R,v)),*[round(q,7)for q in (mean(v),*[mean(c[i]for c in comps)for i in [1,2,0]],min(v),max(v))])
   if f and g==.5:
    for w,k in ((50,4),(200,1)):
     v=[(sum(compute(n,d,a[-1],w,k))-sum(compute(n,d,a[0],w,k)))/n for a in R]
     print('secondary widths',1/w,k,'mean range',mean(v),min(v),max(v))
 print('drift',max(abs(r[-1]-1)for r in rows))
