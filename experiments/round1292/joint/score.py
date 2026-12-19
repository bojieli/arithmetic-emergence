from jobs import schedule
from pathlib import Path
import math,csv,json,re
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];refs={};hashes={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 _,h,d,_,_,seed=expected[f.name]
 result=json.loads(f.read_text())
 tag=result['sha256']
 assert re.fullmatch('[a-f0-9]{64}',tag) and tag not in hashes
 hashes[tag]=f
 case=result['rows']
 assert len(case)==10
 for i,x in enumerate(case):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'])==(h,d,seed,[0,.001,.003,.01,.03][i//2],[1e-6,1e-5][i%2])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['physical'] and x['inferred'])
  assert x['physical']==(x['retention']>=.5 and x['drift']<.001 and x['extra']<.05 and x['readable'])
  rows.append(x)
 ref=Path(f'../../round1279/dilate/1.25_{h}_{round(h/d)}_1.csv')
 if ref.exists():
  if ref not in refs:
   a=list(csv.DictReader(ref.open()))
   refs[ref]=(min(float(x['inner'])/float(a[0]['non']) for x in a),max(abs(float(x['charge'])/float(a[0]['charge'])-1) for x in a))
  checks.append(max(abs(x-case[0][k]) for x,k in zip(refs[ref],['retention','drift'])))
print(len(seen),'of',len(expected),'batches, baseline checks',len(checks),'worst difference',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy discrepancy',max(x['energy_error'] for x in rows))
 for h,d,e in sorted({(x['h'],x['dt'],x['eps']) for x in rows}):
  g=[x for x in rows if (x['h'],x['dt'],x['eps'])==(h,d,e)]
  a=g[::2]
  print(h,d,e,len(a),'pass retention,charge,readable,age',sum(r['retention']>=.5 for r in a),sum(r['drift']<.001 for r in a),sum(r['readable'] for r in a),sum(r['extra']<.05 for r in a),'inference then joint low/high',*[sum(r[k] for r in g[i::2]) for k in ['inferred','joint'] for i in [0,1]])
