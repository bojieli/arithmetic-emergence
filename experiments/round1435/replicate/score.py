from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,_,pct,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==30
 ref,=Path('../../round1364/partition/results').glob('*/'+f.name.replace('_'+str(seed)+'.out','_158.out'))
 old=json.loads(ref.read_text())['rows']
 for x,y in zip(a[:6],old[:6],strict=True):
  for k in ['initial','nonneutral','charge0','retention','scaled','core','drift','energy','rate0','rate1','firstpair','firstpass','extra','physical']:
   checks.append(abs(x[k]-y[k]))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000][j%3],[1e-6,1e-5][j//3%2],[0,.001,.003,.006,.01][j//6])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['beta']=pct/100
  rows.append(x)
print(len(seen),'of 96 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['beta','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
 pairs=[]
 for beta in [.5,.6,.7,1.]:
  for seed in range(3201,3209):
   g=[x for x in rows if x['beta']==beta and x['seed']==seed and x['noise']==1e-6 and x['eps'] in [0,.006] and x['stop']==15000]
   if not g:continue
   pairs.append(dict(beta=beta,seed=seed,grids=len(g)//2,passed=all(r['combined'] for r in g),charge=max(r['drift'] for r in g),extra=max(r['extra'] for r in g),retention=min(r['retention'] for r in g),**{k:all(r[k] for r in g) for k in ['inferred','readout','timing','firstpass','physical']}))
  ready=[r for r in pairs if r['beta']==beta and r['grids']==3]
  print('all grids',beta,len(ready),'passed',sum(r['passed'] for r in ready))
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,pairs[0]);w.writeheader();w.writerows(pairs)
 if len(seen)==96:
  assert len(checks)==8064 and len(pairs)==32
  index={(r['beta'],r['seed']):r for r in pairs}
  print('gained lost',*[sum(index[b,s]['passed'] and not index[c,s]['passed'] for s in range(3201,3209)) for b,c in [(.5,1),(1,.5)]])
  print('charge failures at .7 passing .5',sum(index[.7,s]['charge']>=.001 and index[.5,s]['passed'] for s in range(3201,3209)))
