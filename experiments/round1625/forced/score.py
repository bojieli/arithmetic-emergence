from pathlib import Path
import json,csv
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 x=json.loads(f.read_text())
 ref=Path('../../round1607/history/results')/f.parent.name/f.name
 assert json.loads(ref.read_text())['sha256']==x['reference']
 check=Path('../../round1624/split/results/1607')/f.parent.name/f.name
 if check.exists() and x['valid']:
  y=json.loads(check.read_text())
  assert abs(y['rms']-x['total'])<1e-8 and abs(y['syntheticMiss']-x['sumMiss'])<1e-3
  x['reproduced']=True
 x['pass']=bool(x['physical'] and x['valid'] and x['movingValid'] and x['stationaryValid'] and x['movingMiss']<min(.25,x['stationaryMiss']))
 rows.append(x)
print(len(rows),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,list(dict.fromkeys(k for x in rows for k in x)));w.writeheader();w.writerows(rows)
 for x in rows:print(x['h'],x['dt'],x['seed'],x['pass'],*[x.get(k) for k in ['total','sumMiss','movingMiss','stationaryMiss','movingComplex','stationaryComplex']])
