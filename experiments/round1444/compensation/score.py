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
 if pct==1000:
  ref,=Path('../../round1383/reversal/results').glob('*/'+f.name.replace('_1000_','_32_'))
  orig=json.loads(ref.read_text())
  assert orig['sha256']==digest
  for x,y in zip(a,orig['rows'],strict=True):
   for k,v in y.items():
    if v is None or isinstance(v,bool):assert x[k]==v
    else:checks.append(abs(x[k]-v))
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,7500,15000,30000][j%4],[1e-6,1e-5][j//4%2],[0,-.003,.003,.006,-.006][j//8])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  x['beta']=.32
  x['fraction']=pct/1000
  rows.append(x)
print(len(seen),'of 24 batches, prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['fraction','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint,firstpass,combined',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint','firstpass','combined')])
 assert max(checks,default=0)<1e-7
 paired=[]
 for fraction,h,d in sorted({(x['fraction'],x['h'],x['dt']) for x in rows}):
  for noise in (1e-6,1e-5):
   a=[x for x in rows if (x['fraction'],x['h'],x['dt'],x['noise'],x['stop'])==(fraction,h,d,noise,30000) and x['eps'] in (0,-.006,.006)]
   assert len(a)==3
   c,=[x for x in a if not x['eps']]
   strong=[x for x in a if x['eps']]
   for key in ('odd','even'):assert strong[0][key]==strong[1][key]
   rec=dict(fraction=fraction,h=h,dt=d,noise=noise,initial=c['initial'],charge=c['charge0'],retention=min(x['retention'] for x in a),drift=max(x['drift'] for x in a),absolute=max(x['drift']*abs(x['charge0']) for x in a),added=max(x['extra'] for x in a),odd=strong[0]['odd'],even=strong[0]['even'],timing=all(x['timing'] and x['firstpass'] for x in a),passed=all(x['combined'] for x in a))
   paired.append(rec)
   if noise==1e-6:print('paired',*rec.values())
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,paired[0]);w.writeheader();w.writerows(paired)
 for fraction in sorted({r['fraction'] for r in paired}):
  g=[r for r in paired if r['fraction']==fraction and r['noise']==1e-6]
  print('all grids',fraction,len(g),len(g)==3 and all(r['passed'] for r in g))
  ref={(r['h'],r['dt']):r for r in paired if r['fraction']==1 and r['noise']==1e-6}
  if fraction<1 and len(ref)==len(g)==3:
   ratios=[r['added']/ref[r['h'],r['dt']]['added'] for r in g]
   print('relative',fraction,ratios,max(ratios)<=.8 and all(r['retention']>=.5 and r['drift']<.001 for r in g))
