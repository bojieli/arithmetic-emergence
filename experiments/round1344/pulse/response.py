import csv,collections
from pathlib import Path
g=collections.defaultdict(dict)
for x in csv.DictReader(open('summary.csv')):
 k=tuple(float(x[j]) for j in ['h','dt','noise','seed'])
 g[k][float(x['pulse'])]=x
rows=[]
for k,d in sorted(g.items()):
 assert len(d)==5
 for branch in [0,1]:
  col=f'shift{branch}'
  if not all(x[col] for x in d.values()):continue
  y={a:float(x[col]) for a,x in d.items()}
  odd=(y[.02]-y[-.02])/2;even=(y[.02]+y[-.02])/2
  pred=5*(y[.002]-y[-.002])
  rows.append(dict(h=k[0],dt=k[1],noise=k[2],seed=int(k[3]),branch=branch,positive=y[.02],negative=y[-.02],odd=odd,even=even,pred=pred,residual=abs(pred-odd)))
if rows:
 with open('response.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for grid in sorted({k[:3] for k in g}):
 a=[x for x in rows if (x['h'],x['dt'],x['noise'])==grid]
 print(grid,'total',sum(k[:3]==grid for k in g),'paired seeds',len(a)//2,'above .05',len({x['seed'] for x in a if max(abs(x['positive']),abs(x['negative']))>.05}),'peak odd,even,residual',*[max((abs(x[j]) for x in a),default=None) for j in ('odd','even','residual')])
