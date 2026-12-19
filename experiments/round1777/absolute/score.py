import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 run=int(f.parts[1])
 ref=Path('../../round'+str(run-1))/('slow' if run==1768 else 'width')/'results'/f.parent.name/f.name.replace('1.5_','1.25_',1)
 rows=json.loads(f.read_text())
 assert len(rows)==20
 for r in rows:
  if ref.exists():assert json.loads(ref.read_text())['sha256']==r['base']
  a,b=r['absolute'][0],r['direct'][0]
  print(f.stem,r['site'],r['width'],r['arm'],r['lag'],r['valid'],r['valid'] and max(a,b)<=500,r['valid'] and max(r['peak'],r['spread'])<=.05,*[round(x,5) for x in (a,b,r['peak'],r['spread'])])
