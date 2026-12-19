from jobs import schedule
from pathlib import Path
import math,csv,json,re
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];hashes={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 _,h,d,_,_,seed=expected[f.name]
 result=json.loads(f.read_text())
 tag=result['sha256']
 assert re.fullmatch('[a-f0-9]{64}',tag) and tag not in hashes
 hashes[tag]=f
 case=result['rows']
 assert len(case)==40
 for i,x in enumerate(case):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['window'])==(h,d,seed,[0,.001,.003,.01,.03][i//8],[1e-6,1e-5][i%2],i//2%4)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['physical'] and x['inferred'])
  rows.append(x)
 ref=Path('../../round1292/joint')/f
 if ref.exists():
  a=json.loads(ref.read_text())['rows']
  for x,y in zip(a,[z for z in case if z['window']==0]):
   checks.append(max(abs(x[k]-y[k]) for k in ('retention','drift','inferred','readable')))
print(len(seen),'of',len(expected),'batches, first-window checks',len(checks),'worst difference',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy discrepancy',max(x['energy_error'] for x in rows))
 for e in sorted({r['eps'] for r in rows}):
  for t in range(4):
   g=[r for r in rows if r['eps']==e and r['window']==t]
   a=g[::2]
   print(e,t,len(a),'pass retention,charge,readable,age',sum(r['retention']>=.5 for r in a),sum(r['drift']<.001 for r in a),sum(r['readable'] for r in a),sum(r['extra']<.05 for r in a),'inference then joint low/high',*[sum(r[k] for r in g[i::2]) for k in ['inferred','joint'] for i in [0,1]])
