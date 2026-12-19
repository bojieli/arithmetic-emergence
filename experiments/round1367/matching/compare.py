import csv,json
from pathlib import Path
keys=['near','absolute','initial','charge0','drift','coherence']
controls={(r['h'],r['dt'],r['eps'],r['end']):r for f in Path('.').glob('control_*.json') for r in json.loads(f.read_text())}
for r in csv.DictReader(open('summary.csv')):
 ref=controls.get(tuple(float(r[k]) for k in ['h','dt','eps','end']))
 if ref is None:continue
 if r['pct']=='100':
  assert all(abs(float(r[k])-ref[k])<1e-9 for k in keys)
 if r['end']=='15000':
  print(r['run'],r['h'],r['dt'],r['pct'],r['eps'],'ratios to R1357',*[f'{k}={float(r[k])/ref[k]:.6g}' for k in keys],r['combined'])
