import json
from pathlib import Path
r=json.loads(Path('raw.json').read_text())
assert len(r)==420
print('cross',max(v['cross'] for v in r.values()))
for name in ('rest','smooth','alias','high','blind'):
 for p in (0,1,2):
  def get(d,e=0,z=2):return r[f'{d}/{name}/{e}/{z}/{p}']['sigma']
  vals=[get(d) for d in (1,2,4,8,16,32,64)]
  print(name,p,*[f'{x:.4g}' for x in vals],'ratios',*(round(get(32,0,z)/get(64,0,z),4) for z in (2,3)))
print('rounding',max(abs(v['sigma']-r[k.replace('/0/','/1/')]['sigma']) for k,v in r.items() if '/0/' in k))
