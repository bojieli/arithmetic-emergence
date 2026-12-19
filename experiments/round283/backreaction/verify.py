import json
from pathlib import Path
def read(s):return json.loads(Path(s+'.json').read_text())
p=read('results')
assert len(p)==40
assert all(x['charge']<1e-9 for r in p for x in r['edges'])
assert max(x['amp']for r in p if not r['g']for x in r['edges'])<1e-14
assert all(x['q']<.001 and x['raw']<.001 for x in p if x['g'])
assert max(x['intensity']for x in p if x['g'])>.1
for r in p:
 if r['g']:
  assert all(0.00001<x['C']/r['g']**3<.1 and x['error']<1e-5 for x in r['edges'])
a=read('intensity')
assert len(a)==48 and max(x['corrected']for x in a)<.0001
b=read('empty')
assert len(b)==68 and all(x['err']<.001 for x in b if not x['noise'])
assert all(x['charge']<1e-9 for x in b if not x['oneway'])
assert all(x['charge']>1e-9 for x in b if x['oneway'])
