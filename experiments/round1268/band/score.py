from jobs import schedule
from pathlib import Path
from collections import defaultdict
from math import log2,isfinite
from statistics import median
import csv
old={f.name:f for f in Path('../../round1267/scale/results').glob('*/*.out')}
expected={job:rank for rank,job in schedule()}
rows=defaultdict(list);errs=[];seen=set()
for f in Path('results').glob('*/*.out'):
 n,t,d,s,x,e=f.stem.split('_');n,t,d,s,x,e=job=int(n),int(t),float(d),int(s),int(x),int(e)
 assert job in expected and job not in seen
 rank=expected[job]
 assert f.parent.name==('cloudml' if rank<4 else 'cloudml2' if rank<12 else 'cloudml4' if rank<20 else 'cloudml5')
 seen.add(job)
 r=f.read_text().splitlines()
 assert len(r)==96*(t//100)
 v={};last={}
 for i,line in enumerate(r):
  N,T,D,S,M,J,V=line.split();m,j,y=int(M),int(J),float(V)
  assert (int(N),int(T),float(D),int(S),m,j)==(n,100*(1+i//96),d,s,i%96//8,[0,2,4,6,7,9,10,12][i%8])
  assert isfinite(y) and y>=v.get((m,j),0)
  v[m,j]=y
 if t==100 and d==.025 and not e and x==6:
  prev=old[f'{n}_{t}_{d}_{s}.out'].read_text().splitlines()
  for m,z in [(0,0),(1,3)]:
   for j in (0,2,4,6,7):
    ref=float(prev[16*z+2*j].split()[-1])
    if ref>1e-285:errs.append(abs(v[m,j]/ref-1))
 for j in [6,9]:
  for m in range(12):
   if min(v[m,j],v[m,j+1])>1e-285:rows[n,t,d,x,e,m,j].append((s,log2(v[m,j]/v[m,j+1]),v[m,j]))
print('complete',len(seen),'of',len(expected),'overlap',len(errs),'max rel',max(errs,default=None))
assert max(errs,default=0)<1e-7
with open('summary.csv','w') as f:
 w=csv.writer(f);w.writerow('n t dt exponent energy mode j seeds pmin pmedian pmax peak'.split())
 for k,a in sorted(rows.items()):
  n,t,d,x,e,m,j=k
  if len(a)!=(8 if d==.025 else 4):continue
  assert sorted(z[0] for z in a)==list(range(1,len(a)+1))
  p=[z[1] for z in a]
  w.writerow([*k,len(a),min(p),median(p),max(p),median(z[2] for z in a)])
for n in [11,15,19,25,31,41,51,101]:
 for j in [6,9]:
  a=[rows[n,100,.025,6,0,m,j] for m in range(12)]
  if len(a[1])==8: print(n,j,*[round(median(z[1] for z in l),3) if l else '-' for l in a])
