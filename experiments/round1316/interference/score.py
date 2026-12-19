from pathlib import Path
from jobs import schedule
import json,csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==96
seen=set();rows=[];checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,case,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes[data['sha256']]=f
 a=data['rows']
 assert len(a)==40
 if case==0:
  refs=list(Path('../../round1301/equilibrium/results').glob('*/'+f.name))
  if refs:
   b=json.loads(refs[0].read_text())['rows']
   checks.append(max(abs(x[k]-y[k]) for x,y in zip(a,b,strict=True) for k in ('retention','drift','pair','rate0','rate1','pooled','physical')))
 for i,x in enumerate(a):
  assert (x['h'],x['dt'],x['seed'],x['window'],x['eps'],x['noise'])==(h,d,seed,i//2%4,[0,.001,.003,.006,.01][i//8],[1e-6,1e-5][i%2])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
 for i in range(5):
  for j in (0,1):
   g=a[i*8+j:i*8+8:2];x=g[0]
   r={k:x[k] for k in ('h','dt','seed','eps','noise','power','total','rate0','rate1','pair','pooled','energy_error')}
   r.update(case=case,scale=s,physical=all(y['physical'] for y in g),retention=min(y['retention'] for y in g),drift=max(y['drift'] for y in g),readable=all(y['readable'] for y in g),timing=max(x[k] for k in ('rate0','rate1','pair'))<=.0005)
   r['joint']=r['physical'] and r['timing'] and r['pooled']
   rows.append(r)
print(len(seen),'of 96 batches, controls',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 groups={}
 for r in rows:
  if r['eps']==0 and r['noise']==1e-6:groups.setdefault((r['scale'],r['h'],r['dt']),{})[r['case']]=r
 print('joint passes',sum(r['joint'] for r in rows),'worst energy',max(r['energy_error'] for r in rows))
 for key,g in sorted(groups.items()):
  if all(k in g for k in (3,5,6)):
   rel=2*g[3]['power']/(g[5]['power']+g[6]['power'])
   print(key,'power ratio',rel,'tenfold',rel<=.1)
  for k,x in sorted(g.items()):print(key,k,x['power'],x['total'],x['retention'],x['pair']*1e6,x['timing'],x['physical'])
 assert max(checks,default=0)<1e-8
