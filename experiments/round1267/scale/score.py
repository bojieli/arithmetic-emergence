from pathlib import Path
from statistics import median
from math import log2,isfinite
from collections import defaultdict
data=defaultdict(list);files=set()
for f in Path('results').glob('*/*.out'):
 assert f.name not in files
 files.add(f.name)
 n,t,d,s=f.stem.split('_')
 rows=f.read_text().splitlines()
 assert len(rows)==int(t)//100*96
 for i,row in enumerate(rows):
  N,T,D,S,m,j,v=row.split()
  assert (N,D,S)==(n,d,s) and (int(T),int(m),int(j))==((i//96+1)*100,(i%96)//16,i%16)
  assert isfinite(float(v)) and float(v)>=0
  if t==T:data[int(n),int(t),float(d),int(m),int(j)].append(float(v))
print(len(files),'batches',len(files)*96,'trajectories incl controls')
old=[]
for r in Path('../../round1160/cycles/data.log').read_text().splitlines():
 n,w,m,f,d,v,_=map(float,r.split())
 if w==0 and (k:=(int(n),100,d,int(m),int(2*log2(f)))) in data:
  old.append(abs(median(data[k])/v-1))
print(len(old),'CPU controls worst relative error',max(old))
for t in [100,1000,10000]:
 print('T',t,'N seeds, pure A, p at A, p at A/64, random 1e-6 A, p at A/64, matching coarse p')
 for n in sorted(set(k[0] for k in data if k[1]==t)):
  def x(m,j,d=.025):
   a=data[n,t,d,m,j];return median(a) if a else 0
  def p(m,j,d=.025):
   a,b=x(m,j,d),x(m,j+2,d)
   return round(log2(a/b),4) if min(a,b)>1e-285 else '-'
  print(n,len(data[n,t,.025,0,0]),'%.4g'%x(0,0),p(0,0),p(0,12),'%.4g'%x(3,0),p(3,12),p(0,12,.05))
