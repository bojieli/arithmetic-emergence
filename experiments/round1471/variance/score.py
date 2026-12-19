from pathlib import Path
import csv,json,statistics
rows=[];seen=set()
def key(r):return r['noise'],r['scheme'],r['rule']
for f in Path('results').glob('*/*.out'):
 q=Path('../../round1470/noise')/f
 if not q.exists():continue
 data=json.loads(f.read_text())
 old=json.loads(q.read_text())
 k=data['h'],data['dt'],data['seed']
 assert k not in seen and k==(old['h'],old['dt'],old['seed'])
 seen.add(k)
 index={key(r):r for r in data['rows']}
 assert len(index)==20
 for r in old['rows']:assert index[key(r)]==r
 for r in data['rows']:rows.append(dict(h=k[0],dt=k[1],seed=k[2],**r))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['noise'],r['scheme']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'],r['scheme'])==k]
  def group(label):return {r['seed']:r for r in g if r['rule']==label and r['covered']}
  baseline=group('medium')
  for label in ['medium','fit2','fit3']:
   a=group(label)
   if a:print(*k,label,len(a),sum(r['correct'] for r in a.values()),statistics.median(r['error'] for r in a.values()),sum(a[s]['error']<baseline[s]['error'] for s in a.keys()&baseline.keys()),next(iter(a.values()))['gain'])
