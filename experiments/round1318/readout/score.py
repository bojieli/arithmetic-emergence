from pathlib import Path
import csv,json,math
rows=[];seen=set();checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 a=json.loads(f.read_text())
 run=f.parent.parent.name
 folder='interference'
 b=json.loads((Path(f'../../round{run}/{folder}/results')/f.parent.name/f.name).read_text())['rows']
 scale,h,d,idx,_,seed=f.stem.split('_')
 case=int(idx)
 assert len(a)==10 and (run,f.name) not in seen
 seen.add((run,f.name))
 if case==0:
  refs=list(Path('../../round1308/transfer/results/1301').glob('*/'+f.name))
  if refs:
   ref=json.loads(refs[0].read_text())
   for x,z in zip(a,ref,strict=True):
    assert all(x[k]==z[k] for k in ['accepted','exact','inferred','bands','readout'])
    if x['accepted']:checks.append(max(abs(x[k]-z[k]) for k in ('error','individual','pair')))
 for x,y in zip(a,[r for r in b if r['window']==0],strict=True):
  assert all(x[k]==y[k] for k in ('seed','h','dt','eps','noise','inferred','exact','accepted'))
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  same=[r for r in b if r['eps']==x['eps'] and r['noise']==x['noise']]
  assert len(same)==4
  x.update(run=run,case=case,scale=float(scale),physical=all(r['physical'] for r in same),retained=min(r['retention'] for r in same)>=.5)
  x['timing']=bool(x['readout'] and max(x['individual'],x['pair'])<=.0005)
  x['joint']=x['timing'] and x['physical']
  rows.append(x)
print(len(seen),'of 96 batches')
print('matched accepted baseline traces',len(checks),'max change',max(checks,default=None))
assert max(checks,default=0)<1e-7
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 keys=['run','scale','case','h','dt','eps','noise']
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in keys),[]).append(x)
 for k,g in sorted(groups.items()):
  print(*k,len(g),'accepted,false',sum(x['accepted'] for x in g),sum(x['accepted'] and not x['exact'] for x in g),'infer,readout,timing,retained,physical,joint',*[sum(x[v] for x in g) for v in ('inferred','readout','timing','retained','physical','joint')])
