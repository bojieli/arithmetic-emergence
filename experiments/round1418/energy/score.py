from pathlib import Path
import json,csv
rows=[]
for f in Path('results/1356').glob('*/*.out'):
 g=Path('results/1360')/f.parent.name/f.name
 for a,b in zip(json.loads(f.read_text()),json.loads(g.read_text()),strict=True):
  k={key:a[key] for key in ['h','dt','seed','contrast']}
  assert all(b[key]==v for key,v in k.items())
  num=(b['M']-a['M'])/a['E']
  den=b['M']*(1/b['E']-1/a['E'])
  assert abs(num+den-(b['M']/b['E']-a['M']/a['E']))<1e-12
  rows.append(dict(**k,num=num,den=den,initial=(b['start']-a['start'])/a['E'],paired=(b['same']-a['same'])/a['E'],old=a['time'],new=b['time'],total0=a['total'],total1=b['total'],E0=a['E'],E1=b['E']))
assert len(rows)==len(set((r['h'],r['dt'],r['seed'],r['contrast']) for r in rows))==120
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for c,h,d in sorted(set((r['contrast'],r['h'],r['dt']) for r in rows)):
 g=[r for r in rows if (r['contrast'],r['h'],r['dt'])==(c,h,d)]
 print(c,h,d,sum(r['num']<0<r['den'] for r in g),*[tuple(round(fn(r[k] for r in g),8) for fn in [min,max]) for k in ['num','den','initial','paired','old','new']])
