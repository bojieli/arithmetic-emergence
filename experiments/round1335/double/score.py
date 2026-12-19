from jobs import schedule
from pathlib import Path
import csv,json,math,collections
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
seen=set();hashes={};rows=[];checks=[];mismatches=[]
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==20
 ref=next(Path('../../round1329/persistence/results').glob('*/'+f.name),None)
 if ref is not None:
  for x,y in zip(a[:10],json.loads(ref.read_text())['rows'][10:],strict=True):
   for k,v in y.items():
    if k=='energy':continue
    if v is None or x[k] is None or isinstance(v,bool):
     if x[k]!=v:mismatches.append((f.name,k,v,x[k]))
    else:checks.append(abs(x[k]-v))
 for i,x in enumerate(a):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'],x['stop'])==(h,d,seed,.01,[1e-6,1e-5][i%2],(i%10//2)/4,[7500,15000][i//10])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['timing'] and x['physical'])
  x['retained']=x['retention']>=.5
  x['firsttime']=max(x['ordinary'],x['central'],x['firstpair'])<=.0005
  x['lost']=i>=10 and a[i%10]['joint'] and not x['joint']
  rows.append(x)
print(len(seen),'of 24 batches, prefix values',len(checks),'worst',max(checks,default=None),'classification mismatches',len(mismatches),mismatches[:2])
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 groups=collections.defaultdict(list)
 for x in rows:groups[tuple(x[k] for k in ['lam','noise','h','dt','stop'])].append(x)
 keys='inferred readout timing firsttime retained physical joint lost'.split()
 for key,g in sorted(groups.items()):
  print(*key,len(g),','.join(keys),*[sum(x[k] for x in g) for k in keys])
 assert max(checks,default=0)<1e-7 and not mismatches
