from pathlib import Path
import csv,collections
root=Path('../../round1351/oriented/summary.csv')
if not root.exists() or not Path('summary.csv').exists():
 print('Waiting for phase scan and zero-angle controls')
 raise SystemExit
groups=collections.defaultdict(dict)
for p in [root,Path('summary.csv')]:
 for x in csv.DictReader(p.open()):
  if int(x['seed'])!=84 or float(x['h'])<.5:continue
  key=tuple(float(x[k]) for k in ('h','dt','eps','noise','stop'))
  theta=float(x.get('angle',0))
  assert theta not in groups[key]
  groups[key][theta]=x
rows=[]
for k,b in sorted(groups.items()):
 if len(b)!=9:continue
 limit=0 if b[0]['combined']=='True' else None
 for a in [.025,.1,.2,.4]:
  if limit is None or any(b[t]['combined']!='True' for t in [-a,a]):break
  limit=a
 if k[2]==0 and k[3]==1e-6:print(k,'sampled symmetric limit',limit)
 for a in [.025,.1,.2,.4]:
  r=dict(zip(['h','dt','eps','noise','stop'],k));r.update(angle=a,limit=limit)
  for name in ['retention','firstpair','rate0','rate1','drift','pair','individual']:
   vals=[b[t][name] for t in [-a,0,a]]
   if all(vals):
    l,m,h=map(float,vals)
    r[name+'_odd']=(h-l)/2;r[name+'_even']=(l+h)/2-m
  rows.append(r)
if rows:
 with open('comparison.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
print(len(rows),'of 240 paired comparisons')
