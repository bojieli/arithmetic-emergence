from pathlib import Path
import json
d=json.loads(next(Path('../round1814').glob('*/results/cloudml/0.125_0.0625_0.out')).read_text())
base={(r['sign'],r['site']):r for r in d['rows'] if r['stride']==4}
for name in ['zero','half']:
 rows=[l.split() for l in Path(name+'/summary.txt').read_text().splitlines()]
 assert len(rows)==9 and all(r[4:6]==['True','True'] for r in rows)
 for idx,key in [(8,'rates'),(9,'pairs')]:
  print(name,key,'rest',max(float(r[idx]) for r in rows[:3]),'pulse',max(float(r[idx]) for r in rows[3:]),'reference',max(r[key] for r in base.values()),'max change',max(abs(float(r[idx])-base[['0','.08','-.08'].index(r[2]),int(r[3])][key]) for r in rows))
