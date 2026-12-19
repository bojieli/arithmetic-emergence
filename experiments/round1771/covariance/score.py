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
 gate &= all(r['energy']<=1e-5 and r['replay']<1e-8 for r in rows[:3])
 ratios=[rows[i+2][k][1]/max(1e-15,rows[i][k][1]) for i in [1,2] for k in ['coreErr','sensorErr']]
 print(f.stem,gate,gate and max(ratios)<.5,max(r['replay'] for r in rows[:3]),*ratios,max(r['energy'] for r in rows[3:]))
print(len(seen),'of 24 batches')
