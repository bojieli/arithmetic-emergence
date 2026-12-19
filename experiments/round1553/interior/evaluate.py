from pathlib import Path
import csv,json,statistics
rows=[]
for f in sorted(Path('results/1334').glob('*/*.out')):
 for r in json.loads(f.read_text()):
  r['old']=abs(r['lam']-r['target'])
  r['error']=abs(r['value']-r['target']) if r['accepted'] else None
  r['identified']=bool(r['accepted'] and r['error']<.01 and r['B']>0 and abs((r['B']/.95)**.5-1)<.01)
  rows.append(r)
assert len({(r['h'],r['dt'],r['target'],r['seed']) for r in rows})==len(rows)==120
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
for k in sorted({(r['h'],r['dt']) for r in rows}):
 g=[r for r in rows if (r['h'],r['dt'])==k]
 a=[r for r in g if r['accepted']]
 print(*k,len(g),len(a),sum(r['exact'] for r in a),sum(r['error']<.001 for r in a),sum(r['identified'] for r in a))
 if a:print('medians and max',*[statistics.median(r[c] for r in a) for c in ['old','error']],max(r['error'] for r in a))
