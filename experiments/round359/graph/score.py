from collections import defaultdict
from statistics import mean,stdev
from pathlib import Path
import sys
data=defaultdict(list)
for f in (Path('raw.txt'),Path('larger.txt'),Path('matched.txt')):
 for l in open(f):
  x=list(map(float,l.split()))
  if len(x)==18:
   d,L,seed,fil,g,s=map(float,x[:6])
   data[(int(d),int(L),int(fil),g,int(s),int(seed))].append(x[6:])
samples=defaultdict(list)
for key,x in sorted(data.items()):
 if len(x)!=21:continue
 assert [a[0] for a in x]==list(range(0,161,8))
 d,L,f,g,s,seed=key
 a=x[0];b=x[-1]
 err=max(abs(u[-1]-a[-1])for u in x)
 q=max(abs(u[2]-1)for u in x)
 assert q<1e-9
 if g==0:assert max(abs(u[4]-a[4])for u in x)<1e-9
 if f==2:assert abs(a[-3]-1.2)<1e-9
 dif=[j-i for i,j in zip(a,b)];late=[mean(w)-v for v,w in zip(a,zip(*x[10:]))]
 samples[key[:-1]].append([a[1],a[-3],a[-1],dif[3],dif[4],dif[5],late[3],late[4],b[6],b[7],b[8],dif[-3],dif[-2],dif[-1],dif[3]<-.05 and dif[4]>.05,err,q])
print('D L filter g sub runs beta K0 E0 dHx dHm dHbin lateHx lateHm NIPR peak share10 dK dU dE passes maxDrift maxQ sdHx sdHm')
for key,r in sorted(samples.items()):
 v=[mean(a)for a in zip(*r)]
 y=list(zip(*r))
 print(*key,len(r),*['%.8g'%z for z in [*v[:14],sum(y[14]),max(y[15]),max(y[16]),*(stdev(z)if len(z)>1 else 0 for z in y[3:5])]])
if len(sys.argv)==1:assert len(data)==223 and sum(map(len,samples.values()))==223

from math import exp
with open('occupation.txt','w')as q:
 print('D L filter Neff0_over_N Neff1_over_N Nm0_over_N Nm1_over_N peak_share0 peak_share1 initial_NIPR final_NIPR late_share10 late_NIPR initial_binH final_binH',file=q)
 for key in sorted(samples):
  d,L,f,g,s=key
  if s!=8:continue
  N=L**d
  v=[]
  for seed in range(35901,35905):
   r=data[key+(seed,)]
   a,b=r[0],r[-1]
   v.append([exp(a[3])/N,exp(b[3])/N,exp(a[4])/N,exp(b[4])/N,a[7]/N,b[7]/N,a[6],b[6],mean(y[8]for y in r[10:]),mean(y[6]for y in r[10:]),a[5],b[5]])
  print(d,L,f,*['%.8g'%mean(y)for y in zip(*v)],file=q)
