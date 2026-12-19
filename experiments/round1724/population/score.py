from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parts[1]
 rows=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=[r for r in rows if r['site']==site and r['n']==4]
  print(run,f.stem,site,all(r['valid'] and r['forward'] for r in g),*[round(max(r['short']),2) for r in g],round(max(max(r['long']) for r in g),2))

for r in json.loads(Path('fit.json').read_text()):
 vals=[]
 for seed in [4401,4404,4405,4406,4407,4408]:
  files=list(Path('results/1676').glob(f'*/1.25_0.5_0.125_1_1_{seed}.out'))
  if not files:break
  vals.extend(max(x['short']) for x in json.loads(files[0].read_text()) if x['site']==r['site'] and x['n']==4 and x['i']<=(2 if seed==4401 else 0))
 else:
  assert len(vals)==8 and r['E']-1e-4<=max(vals)<=r['max']+1e-4
