import csv,json,statistics
from pathlib import Path
ref={(float(r['h']),float(r['dt']),int(r['seed'])):float(r['odd']) for r in csv.DictReader(open('../../round1616/moments/summary.csv')) if r['noise']=='1e-06' and r['label']=='dense'}
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 h,d,s=map(float,f.stem.split('_'))
 for r in json.loads(f.read_text()):
  assert abs(r['F']-ref[h,d,s])<1e-10
  rows.append(dict(h=h,dt=d,seed=s,**r))
pred=[]
for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
 for lo in (384,96):
  a=[r for r in rows if (r['h'],r['dt'],r['lo'])==(h,d,lo)]
  assert len(a)==8 and len({r['seed'] for r in a})==8
  pred.append(dict(h=h,dt=d,lo=lo,**{k:statistics.mean(r[k] for r in a) for k in ['F','G','peak','end0','end1','projection']}))
with open('sealed.csv','x') as f:
 w=csv.DictWriter(f,pred[0]);w.writeheader();w.writerows(pred)
