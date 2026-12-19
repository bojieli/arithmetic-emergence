from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
spectra=[];rows=[];seen=set();checks=[];hashes={}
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
 refs=list(Path('../../round1383/reversal/results').glob('*/'+f.name))
 spec=data['spectrum']
 assert all(math.isfinite(v) for v in spec.values())
 pred=.01130973355*(1.25/s)**2
 err=abs(spec['peak']-pred)
 spectra.append(dict(scale=s,h=h,dt=d,**spec,pred=pred,error=err,constant=abs(spec['peak']-.01130973355),passed=err<=.1*pred+2*math.pi/15000))
 if s==1.25:
  ref,=refs
  assert digest==json.loads(ref.read_text())['sha256'];old=json.loads(ref.read_text())['rows']
  for x,y in zip(a,old,strict=True):
   for k,v in y.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,-.003,.003,.006,-.006][j//8])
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
 for x in rows:groups.setdefault(tuple(x[k] for k in ['scale','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
 import statistics
 with open('spectra.csv','w') as f:
  w=csv.DictWriter(f,spectra[0]);w.writeheader();w.writerows(spectra)
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  a=[r for r in spectra if r['scale']!=1.25 and (r['h'],r['dt'])==(h,d)]
  if a:print('width',h,d,len(a),'passed',sum(r['passed'] for r in a),'median errors',*(statistics.median(r[k] for r in a) for k in ('error','constant')))
