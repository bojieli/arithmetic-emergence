from pathlib import Path
import csv,json,statistics
rows=[];seen=set()
for p in sorted(Path('results').glob('*/*.out')):
 q=Path('../../round1469/order')/p
 if not q.exists():continue
 a=json.loads(p.read_text());b=json.loads(q.read_text())
 k=a['h'],a['dt'],a['seed']
 assert k==(b['h'],b['dt'],b['seed']) and k not in seen
 seen.add(k)
 assert len(a['rows'])==12
 for r in a['rows']:
  if r['scheme']=='shared' and r['covered']:
   ref=[v for v in b['rows'] if v['noise']==r['noise'] and v['rule']==r['rule']]
   assert len(ref)==2 and abs(max(v['beforeEnd'] for v in ref)-r['error'])<1e-8
   assert all(v['beforeOK'] for v in ref)==r['correct']
  rows.append(dict(h=k[0],dt=k[1],seed=k[2],**r))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['noise']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'])==k]
  data={}
  for scheme in ['shared','independent']:
   for rule in ['small','medium','quartic']:
    u=[r for r in g if r['scheme']==scheme and r['rule']==rule]
    v={r['seed']:r['error'] for r in u if r['covered']}
    data[scheme,rule]=v
    print(*k,scheme,rule,len(u),len(v),sum(r['correct'] for r in u),statistics.median(v.values()) if v else None)
  q,m,b=data['independent','quartic'],data['independent','medium'],data['shared','quartic']
  seeds=q.keys()&b.keys()
  print('quartic worse',sum(q[s]>m[s] for s in q.keys()&m.keys()),'median ratio',statistics.median(q[s] for s in seeds)/statistics.median(b[s] for s in seeds) if seeds and statistics.median(b[s] for s in seeds) else None)
