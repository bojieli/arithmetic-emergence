from pathlib import Path
import json
root=Path('../../round1748/noise/results/1692')
files=sorted(root.glob('*/1.25_0.5_0.125_1_1_*.out'))
assert sorted(int(f.stem[-4:]) for f in files)==list(range(4401,4409))
for noise in [1e-6,1e-5]:
 rows=[]
 for f in files:
  raw=json.loads((Path('../../round1692/pair/results')/f.parent.name/f.name).read_text())['rows']
  obs=[x for x in json.loads(f.read_text()) if x['noise']==noise and x['arm']!=0]
  assert sorted(x['arm'] for x in obs)==[1,2,3,4]
  for x in obs:
   r=raw[x['arm']]
   assert x['seed']==int(f.stem[-4:]) and r['arm']==x['arm']
   rows.append((r,x))
 print(noise,len(rows),sum(x.get('passed',False) for r,x in rows),sum(x.get('exact',False) for r,x in rows),min(r['retention'] for r,x in rows),max(x['worst'] for r,x in rows),max(x['short'] for r,x in rows),max(x['peak'] for r,x in rows),sum(x['peak']<=.05 for r,x in rows))
