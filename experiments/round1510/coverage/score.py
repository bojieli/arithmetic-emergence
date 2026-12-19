import csv,json,statistics
from pathlib import Path
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 run=int(f.parts[1])
 _,h,dt,_,c,s=map(float,f.stem.split('_'))
 k=run,h,int(c) if run==1479 else -1,int(s)
 assert k not in seen
 seen.add(k)
 entries=json.loads(f.read_text())
 assert len(entries)==12 and len({(x['eps'],x['t']) for x in entries})==12
 for x in entries:rows.append(dict(run=run,h=h,code=k[2],seed=k[3],**x))
print(len(seen),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 def key(r):return r['run'],r['h'],r['code'],r['eps'],r['t']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  margins=[r['margin'] for r in g if r['margin'] is not None]
  print(*k,len(g),sum(r['exact'] for r in g),sum(r['ok'] for r in g),sum(r['ok'] and not r['exact'] for r in g),sum(r['identified'] and r['inferred'] for r in g),statistics.median(margins) if margins else None)
