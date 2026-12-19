from math import hypot
def summarize(rows):
 def stat(v):return [min(v),sum(v)/len(v),max(v)]
 r={}
 for t0,t1,k in [(2400,4000,'early'),(20000,24000,'late')]:
  selected=[x for x in rows if t0<=x[0]<=t1]
  v=[]
  for x in selected:
   a,b,c,d=x[8:12];m=a+b
   small=.5*(m-hypot(a-b,2*hypot(c,d)))
   assert small>=-1e-12
   v.append((a,b,2*c,m,m+2*c,small,small/m if m else 0))
  r[k]={key:stat(z)for key,z in zip(['A','B','cross','incoherent','coherent','small','fraction'],zip(*v))}
 r.update(E0=rows[0][1],dE=max(abs(x[1]+x[2]-rows[0][1])for x in rows),dM=max(abs(x[t]-rows[0][t])for x in rows for t in [4,5]),overlap=max(hypot(x[6],x[7])for x in rows),edge=max(x[3]for x in rows))
 return r
from pathlib import Path
import json,gzip
def read(path):
 with gzip.open(path,'rt')as f:
  return [list(map(float,x.split()))for x in f]
if __name__=='__main__':
 d={p.name[:-7]:summarize(read(p))for p in sorted(Path('../../round352/hierarchy').glob('*.raw.gz'))}
 assert len(d)==76
 Path('coherent_rank.json').write_text(json.dumps(d,separators=(',',':')))
