from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,angle,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==30
 refs=list(Path('../../round1357/long/results').glob('*/'+f.name.replace('_0_1_158','_3_1_158')))
 if angle==0:
  ref,=refs
  assert digest==json.loads(ref.read_text())['sha256']
  old=json.loads(ref.read_text())['rows']
  for x,y in zip(a,old,strict=True):
   for k,v in y.items():
    if k=='energy':continue
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000][j%3],[1e-6,1e-5][j//3%2],[0,.001,.003,.006,.01][j//6])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['angle']=angle
  x['negative'],x['positive']=data['spectra'][j//18] if j//6 in (0,3) else (None,None)
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['angle','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
 pairs={(x['angle'],x['h'],x['dt'],x['eps']):x for x in rows if x['stop']==15000 and x['noise']==1e-6 and x['eps'] in [0,.006]}
 for (j,h,d,e),x in sorted(pairs.items()):
  if j%2 or (j+1,h,d,e) not in pairs:continue
  y=pairs[j+1,h,d,e]
  assert min(x['negative'],y['negative'])>0
  if e==0:assert max(abs(x[t]-y[t]) for t in ['charge0','initial'])<1e-10
  ratio=y['negative']/x['negative']
  print('pair',j//2,h,d,e,ratio,ratio>2 or ratio<.5,*[(r['positive'],r['drift'],r['combined']) for r in [x,y]])
