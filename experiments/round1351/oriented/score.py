from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,_,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==20
 refs=list(Path('../../round1318/readout/results/1316').glob('*/'+f.name))
 ref=json.loads(refs[0].read_text()) if refs else None
 prior=list(Path('../../round1316/interference/results').glob('*/'+f.name))
 old=json.loads(prior[0].read_text())['rows'] if prior else None
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,round(4800*s*s)][j%2],[1e-6,1e-5][j//2%2],[0,.001,.003,.006,.01][j//4])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  if j%2==0 and ref:
   y=ref[j//2]
   assert all(x[k]==y[k] for k in ('accepted','exact','inferred','bands','readable','readout'))
   if y['accepted']:checks.append(max(abs(x[k]-y[k]) for k in ('pair','individual','error')))
  if j%2==0 and old:
   b=[y for y in old if y['eps']==x['eps'] and y['noise']==x['noise']]
   assert len(b)==4
   for k,l,op in [('rate0','rate0',max),('rate1','rate1',max),('firstpair','pair',max),('retention','retention',min),('drift','drift',max),('extra','extra',max)]:
    checks.append(abs(x[k]-op(y[l] for y in b)))
  x['control']=seed==84
  rows.append(x)
print(len(seen),'of 29 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['control','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
