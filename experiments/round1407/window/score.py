from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('results').glob('1383/*/*.out')):
 rows.extend(json.loads(f.read_text()))
assert len(set((x['h'],x['dt'],x['beta'],x['mode'],x['start'],x['w']) for x in rows))==len(rows)
print(len(rows)//24,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for mode in ['plus','minus','odd','even']:
  for w in [60,600,1200]:
   a=[r for r in rows if r['start']==15000 and r['w']==w and r['mode']==mode]
   print(mode,w,len(a),'above',sum(r['peak']>=.05 for r in a),'at .32',[(r['h'],r['dt'],r['peak']) for r in a if r['beta']==.32])
