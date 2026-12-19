from pathlib import Path
import json,csv
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 ref=json.loads((Path('../../round1301/equilibrium')/f).read_text())['rows']
 assert len(data)==5 and len(ref)==40
 for i,x in enumerate(data):
  g=ref[8*i:8*i+8:2]
  y=g[0]
  assert abs(x['minimum']-min(r['retention'] for r in g))<1e-12
  assert abs(x['original_worst']-max(y[k] for k in ['rate0','rate1','pair']))<1e-9
  x.update(scale=float(f.name.split('_')[0]),h=y['h'],dt=y['dt'],seed=y['seed'],eps=y['eps'],physical=all(r['physical'] for r in g),inferred=y['pooled'])
  x['screen']=x['late_worst']<=.0005 and x['physical'] and x['inferred']
  rows.append(x)
print(len(seen),'of 288 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:groups.setdefault((x['scale'],x['h'],x['dt'],x['eps']),[]).append(x)
 for k,g in sorted(groups.items()):
  print(*k,len(g),'launch,min,tmin,end,core_end',*[round(g[0][j],5) for j in ['launch','minimum','tmin','end','core_end']],'early,late worst ppm',*[round(max(x[j+'_worst'] for x in g)*1e6,2) for j in ['early','late']],'screen',sum(x['screen'] for x in g))
