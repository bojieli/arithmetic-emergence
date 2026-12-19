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
 assert len(a)==40
 refs=list(Path('../../round1364/partition/results').glob('*/'+f.name))
 if pct==100 and refs:
  ref,=refs
  old=json.loads(ref.read_text())['rows']
  for x,y in zip([v for v in a if v["stop"]<=15000],old,strict=True):
   for k,v in y.items():
    if k in ('energy','initial'):continue
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,.001,.003,.006,.01][j//8])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['beta']=pct/100
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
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
for x in rows:
 if x['stop']!=30000 or x['noise']!=1e-6 or x['eps'] not in (0,.006):continue
 k=(x['beta'],x['h'],x['dt'],x['eps'])
 print('age',k,x['combined'],x['extra'],x['ageGap'],x['ageBest'],x['knownBest'])
 for f in Path('../../round1386/affine/results/1370').glob('*/*.out'):
  for r in json.loads(f.read_text()):
   if r['detector']=='inferred' and r['start']==1204 and r['noise']==1e-6 and (r['beta'],r['h'],r['dt'],r['eps'])==k and x['ageBest'] is not None:
    print('optimal change',k,x['ageBest']-r['upper'])
 for f in Path('../../round1370/lifetime/results').glob('*/'+ '_'.join(map(str,[1.25,x['h'],x['dt'],3,round(100*x['beta']),158]))+'.out'):
  for y in json.loads(f.read_text())['rows']:
   if (y['stop'],y['eps'],y['noise'])==(30000,x['eps'],1e-6):print('additional change',k,x['extra']-y['extra'])
