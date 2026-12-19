from pathlib import Path
import json
v=json.loads(Path('results.json').read_text())
main=[x for z in v if z['q'] and not z['t']for x in z['trials']]
assert len(main)==1053 and all(x['gap']>1e-11 and x['raw']<1e-12 and x['e']==x['y']for x in main)
assert min(x['gap']for x in main)>4e-9
for z in v:
 if not z['q'] or z['t']:
  assert all(x['gap']<=1e-11 for x in z['trials']if x['a']*x['b'])
u=json.loads(Path('cycle.json').read_text())
w=[x for x in u if x['b'] and x['q']]
assert len(w)==648 and all(x['error']<1e-8 and x['expected']==x['decoded'] for x in w)
assert max(x['peak']for x in u if not x['q'])<1e-12
print([sum(x['e']==x['noisy'][j][0]for x in main)for j in range(3)])
