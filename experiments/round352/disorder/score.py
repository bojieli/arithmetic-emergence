from math import comb,log10,log,exp,lgamma,sqrt
from statistics import mean,median
def read(fn):return [list(map(float,l.split()))for l in open(fn)]
def bound(N,T,M):
 # For Dirichlet(1,...,1), sum in a size 27 cube has Beta(27,N-27) law.
 logs=[lgamma(N)-lgamma(j+1)-lgamma(N-j)+j*log(.1)+(N-1-j)*log(.9)for j in range(27)]
 z=max(logs)
 return (log(N*(T+1)*M)+z+log(sum(exp(x-z)for x in logs)))/log(10)
print('L ensemble sign max_cube_frac late_cube_mean peak_density_range late_NIPR_mean min_IPRmean max_IPRmean longest maximum_fid')
for l in [10,20,30]:
 a=read('runs%d.txt'%l);N=l**3
 assert len(a)==(61 if l!=30 else 58)
 for k in range(3):
  for g in [0,.5,-.5]:
   s=[v for v in a if v[2:5]==[k,g,160]]
   assert len(s)==6
   print(l,k,g,*['%.7g'%x for x in [max(v[8]for v in s),mean(v[10]for v in s),min(v[12]*N for v in s),max(v[12]*N for v in s),mean(v[15]for v in s),min(v[15]for v in s),max(v[15]for v in s),max(v[16]for v in s),max(v[18]for v in s)]])
 print('bound',l,bound(N,1280,18),2*N/(N+1),'charge',max(x[5]for x in a),'reverse',max(x[6]for x in a))
 for v in a:
  if v[2]>=3 or v[4]>160:
   print('control',l,*['%.6g'%v[i]for i in [2,3,4,8,10,16,17,18,19]])
