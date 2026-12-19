from pathlib import Path
import json,csv
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
print(len(files),'of 24 batches')
assert len(rows)==len(files)*10==len({(r['h'],r['dt'],r['seed'],r['label'],r['arm']) for r in rows})
if not rows:quit()
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for label in ['dense','3592_16']:
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  a=[r for r in rows if (r['label'],r['h'],r['dt'])==(label,h,d)]
  if not a:continue
  seeds={r['seed'] for r in a}
  assert len(a)==5*len(seeds)
  def count(k):return sum(all(x[k] for x in a if x['seed']==s) for s in seeds)
  print(label,h,d,len(seeds),'original valid pass wrong arms',count('original'),count('valid'),count('passed'),sum(r['wrong'] for r in a),'interaction',[(r['seed'],r['interaction']) for r in a if 'interaction' in r])
