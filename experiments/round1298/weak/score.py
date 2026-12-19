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
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['window'])==(h,d,seed,[0,.0003,.0005,.0007,.001][i//8],[1e-6,1e-5][i%2],i//2%4)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['physical'] and x['inferred'])
  rows.append(x)
print(len(seen),'of',len(expected),'batches')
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
 for e in sorted({r['eps'] for r in rows}):
  for n in (1e-6,1e-5):
   a=[r for r in rows if r['eps']==e and r['noise']==n]
   groups=[a[i:i+4] for i in range(0,len(a),4)]
   assert all([x['window'] for x in g]==list(range(4)) for g in groups)
   print(e,n,len(groups),'all windows raw read,age,forward read,age,inferred,joint',*[sum(all(x[k] if k not in ('extra','rawerror') else x[k]<.05 for x in g) for g in groups) for k in ('rawread','rawerror','readable','extra','inferred','joint')])
   print('pooled accept, inferred, joint',sum(g[0]['poolaccept'] for g in groups),sum(g[0]['pooled'] for g in groups),sum(g[0]['pooled'] and all(x['physical'] for x in g) for g in groups))
   if e==0:assert not any(x['accepted'] or x['poolaccept'] for x in a)
   for key in ('accepted','exact','inferred','physical','joint','pooled'):
    if key!='pooled':assert all(not x[key] or x['accepted'] for x in a if key in ('exact','inferred','joint'))
   for grid in sorted(set((x['h'],x['dt']) for x in a)):
    b=[g for g in groups if (g[0]['h'],g[0]['dt'])==grid]
    print(grid,len(b),'joint pooled, all windows',sum(g[0]['pooled'] and all(x['physical'] for x in g) for g in b),sum(all(x['joint'] for x in g) for g in b))
