from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
assert len(rows)==len(files)*20==len({(x['h'],x['dt'],x['seed'],x['label'],x['noise'],x['arm']) for x in rows})
print(len(files),'of 24 batches')
if not rows:quit()
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for key in sorted({(r['h'],r['dt'],r['noise'],r['label']) for r in rows}):
 a=[r for r in rows if (r['h'],r['dt'],r['noise'],r['label'])==key]
 seeds={r['seed'] for r in a}
 def count(k):return sum(all(x.get(k,False) for x in a if x['seed']==s) for s in seeds)
 print(key,len(seeds),'valid pass strict improvement',count('valid'),count('passed'),count('strict'),sum(r.get('improvement',0)>=10 for r in a),'worst absolute',max((r['absolute'] for r in a if r['valid']),default=None))
 for r in a:
  if 'interaction' in r:print(r['seed'],r['interaction'],r['relative'],r['improvement'])
