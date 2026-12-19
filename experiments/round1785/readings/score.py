from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 rows=json.loads(f.read_text())
 assert len(rows)==20
 for start in [1204,15000]:
  for ids in [(1,2),(3,4)]:
   r=[x for x in rows if x['arm'] in ids and x['start']==start]
   print(f.stem,start,ids[0],all(x['valid'] for x in r),*[round(max(x['ppm'][k] for x in r),3) for k in range(3)],round(max(x['spread'] for x in r),6))
exec(Path('compare.py').read_text())
