import json
from pathlib import Path
from jobs import schedule
expected={'_'.join(map(str,j))+'.out' for _,j in schedule()}
seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name in expected and f.name not in seen
 seen.add(f.name)
 rows=json.loads(f.read_text())['rows']
 assert [r['arm'] for r in rows]==list(range(5))
 gate=all(r['core'] and r['far'] and r['charge']<.001 and r['pre']<1e-8 and r['overlap']<1e-8 and r['retention']>=.5 for r in rows)
 gate &= all(r['energy']<=1e-5 and r['replay']<1e-8 for r in rows[:1])
 ref=json.loads((Path('../../round1771/covariance/results')/f.parent.name/f.name).read_text())['rows']
 gate &= all(r['core'] and r['far'] and r['charge']<.001 and r['retention']>=.5 and r['pre']<1e-8 and r['overlap']<1e-8 for r in ref)
 gate &= all(r['energy']<=1e-5 and r['replay']<1e-8 for r in ref[:3])
 for j in range(4):
  vals=[r['response'][j] for r in rows[1:]]
  print(f.stem,j,gate,gate and all(abs(x/b-1)<=.2 and y<=.2 for (x,y),b in zip(vals,[2,.5,-.5,-1])),[round(x,5) for x,y in vals],max(y for x,y in vals))
print(len(seen),'of 24 batches')
