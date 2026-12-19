from pathlib import Path
from collections import defaultdict
from statistics import median
import csv,math,sys
sys.path.insert(0,'../../round1312/crossover')
from jobs import schedule
want={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];groups=defaultdict(list)
def peak(x):return max(map(abs,x))
for f in sorted(Path('../../round1312/crossover/results').glob('*/*.out')):
 n,T,d,seed=want[f.name]
 assert f.name not in seen
 seen.add(f.name)
 a={}
 for line in f.read_text().splitlines():
  N,t,dt,s,m,e,j,k,p,y,q=map(float,line.split())
  if m!=2:continue
  assert (N,dt,s)==(n,d,seed) and q>0 and abs(y)<=p and math.isfinite(p)
  a[e,j,k,t]=(y*q,q)
 assert len(a)==240
 for j in range(6,10):
  for sign in (1,-1):
   sample=[];even=[];odd=[];res=[];er=[];orr=[];re=[];ro=[]
   for t in range(100,1001,100):
    def part(e,k):
     x,q=a[e,j,1,t];y,r=a[e,j,-1,t]
     assert q==r
     return (x+k*y)/2
    v,q=a[6,j,sign,t]
    E=part(9,1)*1e6;O=sign*part(3,-1)*1e-9
    sample.append(v/q);even.append(part(6,1)/q);odd.append(sign*part(6,-1)/q)
    res.append((v-E-O)/q);er.append((v-E)/q);orr.append((v-O)/q)
    re.append((E-part(6,1))/q);ro.append((O-sign*part(6,-1))/q)
   scale=peak(sample)
   assert min(scale,peak(even),peak(odd))>1e-285
   row=dict(n=n,dt=d,seed=seed,j=j,sign=sign,error=peak(res)/scale,even_only=peak(er)/scale,odd_only=peak(orr)/scale,even_error=peak(re)/peak(even),odd_error=peak(ro)/peak(odd),cancellation=scale/(peak(even)+peak(odd)))
   rows.append(row)
   if seed!=1:groups[n,d,j].append(row)
print(len(seen),'of 72 batches',len(rows),'histories')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,g in sorted(groups.items()):
  err=[x['error'] for x in g]
  print(*k,len(g),'median,max',median(err),max(err),'above .01, improved, cancellations',sum(x>.01 for x in err),sum(x['error']<min(x['even_only'],x['odd_only']) for x in g),sum(x['cancellation']<.1 for x in g))
