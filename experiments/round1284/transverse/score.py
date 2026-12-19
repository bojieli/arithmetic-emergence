import math,csv,collections
from jobs import schedule
from pathlib import Path
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
rows=[]
charge=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,l,F,seed=expected[f.name]
 z=[list(map(float,line.split())) for line in f.read_text().splitlines()]
 assert len(z)==401
 for i,x in enumerate(z):
  assert len(x)==14 and x[0]==12*i and all(map(math.isfinite,x))
  assert all(x[k]>=x[k+1]>=0 and x[k]>0 for k in range(2,14,3))
 ref=next(Path('../../round1281/extended/results').glob('*/'+f.name.replace(f'_{l}_{F}_{seed}.out',f'_1_{F}_{seed}.out')),None)
 if ref:
  q=[float(line.split()[1]) for line in ref.read_text().splitlines()]
  assert len(q)==len(z)
  charge.extend(abs(x[1]-a)/q[0] for x,a in zip(z,q))
 for k in range(4):
  i=2+3*k
  peak=max(z,key=lambda x:x[i])
  rows.append(dict(leak=z[-1][i+2],seed=seed,direction=k,h=h,dt=d,ell=l,full=F,peak=math.sqrt(peak[i]/z[0][i]),early=math.sqrt(max(x[i] for x in z[:101])/z[0][i]),time=peak[0],final=math.sqrt(z[-1][i]/z[0][i]),inner_final=math.sqrt(z[-1][i+1]/z[0][i]),variation=max(abs(x[i]/z[0][i]-1) for x in z)))
print(len(seen),'of',len(expected),'batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('charge checks',len(charge),'max difference',max(charge,default=None))
 print('max leakage',max(x['leak'] for x in rows),'flags',sum(x['leak']>1e-8 for x in rows))
 free=[r['variation'] for r in rows if not r['full']]
 print('free max variation',max(free,default=None),'flags',sum(x>.0001 for x in free))
 for l in [0,1,2]:
  a=[r for r in rows if r['full'] and r['ell']==l]
  if not a:continue
  print(l,'trajectories',len(a),'max early,peak,inner final',*[max(x[k] for x in a) for k in ('early','peak','inner_final')],'above two',sum(x['peak']>2 for x in a))
  groups=collections.defaultdict(dict)
  for r in a:groups[r['seed'],r['direction']][r['h'],r['dt']]=r['peak']
  diffs=[abs(g[x]/g[y]-1) for g in groups.values() for x,y in [((1,.125),(1,.0625)),((1,.0625),(.5,.0625))] if x in g and y in g]
  print('refinement comparisons',len(diffs),'max',max(diffs,default=None),'flags',sum(x>.05 for x in diffs))
