import json
from pathlib import Path
for f in sorted(Path('results/1788').glob('*/*.out')):
 ref=Path('../../round1787/memory/results/1774')/f.parent.name/f.name
 def read(path):
  return {(r['site'],r['late']):r for r in json.loads(path.read_text()) if (r['p'],r['q'])==(576,1152)}
 a,b=read(f),read(ref)
 assert a.keys()==b.keys() and len(a)==4
 for k,x in a.items():
  y=b[k]
  assert x['start']==y['start'] and x['end']==y['end']
  ok=x['valid'] and y['valid']
  print(f.stem,k,ok,ok and x['error']<min(.2,.5*y['error']),x['error'],y['error'],x['rms'],y['rms'])
