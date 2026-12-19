import json
from pathlib import Path
base=Path('../../round1722/frozen')
s=(base/'remote.py').read_text()
coeff={(r['site'],4):r['c'] for r in json.loads(Path('fit.json').read_text())}
Path('remote.py').write_text('coeff='+repr(coeff)+'\n'+s.split('\n',1)[1].replace('for n in [0,2,4]:','for n in [0,4]:'))
s=(base/'score.py').read_text()
s=s[:s.index('  if f.name')]+s[s.index('  print(run'):]
s+="""
for r in json.loads(Path('fit.json').read_text()):
 vals=[]
 for seed in [4401,4404,4405,4406,4407,4408]:
  files=list(Path('results/1676').glob(f'*/1.25_0.5_0.125_1_1_{seed}.out'))
  if not files:break
  vals.extend(max(x['short']) for x in json.loads(files[0].read_text()) if x['site']==r['site'] and x['n']==4 and x['i']<=(2 if seed==4401 else 0))
 else:
  assert len(vals)==8 and r['E']-1e-4<=max(vals)<=r['max']+1e-4
"""
Path('score.py').write_text(s)
