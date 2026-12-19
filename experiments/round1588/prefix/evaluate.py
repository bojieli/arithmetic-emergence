from pathlib import Path
import csv,json
seen=set();rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 ref=Path('../../round1561/timing')/f
 bounds=Path('../../round1587/minimax')/f
 if not ref.exists() or not bounds.exists():continue
 orig=json.loads(ref.read_text());oracle=json.loads(bounds.read_text())
 assert f.name not in seen
 seen.add(f.name)
 for i,(r,b) in enumerate(zip(json.loads(f.read_text()),orig,strict=True)):
  for k,v in b.items():assert v==r[k] or (isinstance(v,float) and abs(v-r[k])<1e-9)
  bound=oracle[6*(i//2)+5]
  assert bound['target']==r['target'] and bound['loc']=='pooled' and bound['interval']=='late'
  for label in ['observer','pooled']:
   a=r.get(label,dict(train=None,core=None,far=None,worst=None,passed=False))
   rows.append(dict(seed=r['seed'],h=r['h'],dt=r['dt'],target=r['target'],noise=r['noise'],method=label,identified=r['identified'],readout=r['readout'],baseline=r['late'] and r['identified'],original=r.get('lateRate'),cleanLower=bound['lower'],**a))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 def key(r):return r['h'],r['dt'],r['noise'],r['target'],r['method']
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  print(k,len(g),sum(r['baseline'] for r in g),sum(r['passed'] for r in g),max([round(1e6*r['worst'],2) for r in g if r['worst'] is not None],default=None),'lost',[r['seed'] for r in g if r['baseline'] and not r['passed']])
