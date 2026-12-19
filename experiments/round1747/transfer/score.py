import json
from pathlib import Path
cert=json.loads(Path('../../round1746/rotation/certificate.json').read_text())
train={}
for f in sorted(Path('results').glob('*/*/*.out')):
 data=json.loads(f.read_text())
 for site in ['core','sensor']:
  for n in [0,1130,4520]:
   rows=[r for r in data if r['site']==site and r['n']==n]
   assert len(rows)==5
   if f.parts[1]=='1676' and f.stem.startswith('1.25_0.5_0.125_1_1_') and int(f.stem[-4:]) in [4401,4404,4405,4406,4407,4408]:
    train.setdefault(site+str(n),[]).extend(rows[:3 if f.stem.endswith('4401') else 1])
   if f.parts[1]=='1726' and f.stem=='1.25_0.5_0.125_1_1_4401':
    train.setdefault(site+str(n),[]).extend(rows[1:])
   print(f.parts[1],f.stem,site,n,all(r['valid'] and r['forward'] for r in rows),round(max(r['peak'] for r in rows),6),*[round(max(max(r[k]) for r in rows),3) for k in ['short','long']])
for key,g in train.items():
 if len(g)==12:
  assert abs(max(r['peak'] for r in g)-cert[key]['upper'])<1e-7
  assert abs(max(max(r['short']) for r in g)-cert[key]['ppm'])<1e-4
