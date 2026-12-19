from pathlib import Path
import json
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 24 batches')
for f in files:
 rows=json.loads(f.read_text())
 for site in ('core','sensor'):
  g=[r for r in rows if r['site']==site]
  assert [r['delay'] for r in g]==[0,1695,2260]
  print(f.stem,site,all(r['valid'] for r in g),*[g[2][k]['amp']/g[1][k]['amp'] for k in ['odd','raw']])
  for r in g:print(r['delay'],r['odd']['amp'],r['odd']['slope'],*[max(max(s[key][j]) for s in r['scores']) for key in ['full','late'] for j in [0,1]])
