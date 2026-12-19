from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
assert len(rows)==2*len(files)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 for r in rows:print(r['seed'],r['h'],r['dt'],r['noise'],r['valid'],r['wrong'],*[r.get(k) for k in ('margin','lam','worst','error','fixed0','fixed24','fixed48')])
