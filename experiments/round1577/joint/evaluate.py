from pathlib import Path
import json,csv
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 group=json.loads(f.read_text())
 assert len(group)==6 and f.name not in seen
 seen.add(f.name);rows.extend(group)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for h,e in sorted({(r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if r['h']==h and r['eps']==e]
  paired=[]
  for i in [0,1]:
   a=[r for r in g if r['unequal']==i]
   paired.append({r['seed'] for r in a if r['joint']})
   print(h,e,i,len(a),*[sum(r[k] for r in a) for k in ['old','accepted','exact','passed','joint']],'fallback',[(r['seed'],r['stage']) for r in a if r.get('stage')],'lost',[r['seed'] for r in a if r['old'] and not r['joint']])
  print('paired',sorted(paired[0]&paired[1]))
