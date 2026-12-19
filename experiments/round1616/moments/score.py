import csv,json
from pathlib import Path
ref={(float(r['h']),float(r['dt']),int(r['seed']),float(r['noise']),r['label'],int(r['width']),float(r['pulse'])):[float(r['end0']),float(r['end1'])] for r in csv.DictReader(open('../../round1615/elapsed/summary.csv'))}
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 h,d,seed=map(float,f.stem.split('_'))
 for r in json.loads(f.read_text()):
  ends=[x for w in [96,384,576] for p in [.02,-.02] for x in ref[h,d,seed,r['noise'],r['label'],w,p]]
  assert max(abs(x-y) for x,y in zip(r.pop('ends'),ends,strict=True))<1e-8
  rows.append(dict(h=h,dt=d,seed=int(seed),**r))
assert len(rows)==96
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for label in ['dense','3592_16']:
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   a=[r for r in rows if (r['h'],r['dt'],r['label'],r['noise'])==(h,d,label,noise) and r['seed']!=145]
   print(noise,label,h,d,'wins square fourth evenSquare',*[sum(r[x]<r[y] for r in a) for x,y in [('square','linear'),('fourth','square'),('evenSquare','evenLinear')]],'max errors',*[round(max(r[k] for r in a),6) for k in ('joint','terminal','jointSquare')])
