from pathlib import Path
import json,csv
records={}
for p in Path('results').glob('*/*/*.out'):
 for r in json.loads(p.read_text()):
  key=(p.parts[1],r['h'],r['dt'],r['pct'],r['eps'])
  assert key not in records
  records[key]=dict(run=key[0],**r)
print(len(records)//2,'of 48 batches')
if records:
 with open('work.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=next(iter(records.values())))
  w.writeheader()
  for key,r in sorted(records.items()):
   w.writerow(r)
   if r['pct'] in [70,100] and not r['eps']:print(key,*['%.6g'%r[k] for k in 'start end radial direct feedback rms resid resid_s'.split()])
 for k in ['rms','resid','resid_s']:print(k,max(r[k] for r in records.values()))
