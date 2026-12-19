from pathlib import Path
import csv,json
rows=[r for f in sorted(Path('results').glob('*/*/*.out')) for r in json.loads(f.read_text())]
assert len(rows)==48
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  a=[r for r in rows if (r['noise'],r['h'],r['dt'])==(noise,h,d)]
  print(noise,h,d,*[(k,sum(x[k] for x in a)) for k in ('original','exact','pre','sparse','qualified','wrong','passed')])
