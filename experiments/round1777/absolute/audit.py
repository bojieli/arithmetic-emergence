from pathlib import Path
import json
for seed in [4401,4406,4407,4408]:
 f,=Path('results/1768').glob(f'*/1.5_0.5_0.125_1_1_{seed}.out')
 d=json.loads(f.read_text())
 assert len(d)==20
 for x in d:
  assert x['valid']
  if not x['arm']:continue
  assert (max(x['absolute'][0],x['direct'][0])<=500)==(x['width']==2304)
  assert max(x['spread'],x['peak'])>.05
  for k in ['absolute','direct']:
   v,i,j,a,b=x[k]
   assert 1204<=a and b<=19176 and b-a>=x['lag']
   assert 0<=i<4 and ((k=='absolute' and j==-1) or (k=='direct' and 0<=j<i))
 print(seed,'passed audit')
