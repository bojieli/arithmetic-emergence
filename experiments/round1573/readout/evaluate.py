from pathlib import Path
import csv,json
rows=[]
for row in csv.DictReader(open('../../round1526/scaling/scaling.csv')):
 h,d,seed=row['h'],row['dt'],row['seed']
 paths=list(Path('results').glob(f'*/1.25_{h}_{d}_3_32_{seed}.json'))
 if not paths:continue
 path,=paths
 r=json.loads(path.read_text())
 check=max(abs(r[k]-float(row[k])) for k in ['linear','weak','strong','cubic'])
 assert check<1e-9
 out=dict(h=h,dt=d,seed=seed,maxW=max(r['peaks']),check=check)
 for label in ['total','motion','readout','second','third','rest']:
  for name,v in zip(['Rms','Share','Correction','Ratio'],r[label]):out[label+name]=v
 assert abs(out['motionShare']+out['readoutShare']-1)<1e-9
 rows.append(out)
print(len(rows),'of 24 triples')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'])==key]
  print(key,len(g),'motion dominates and improves',sum(r['motionShare']>.5 and r['motionRatio']<=.5 for r in g))
  for r in g:print(*(r[k] for k in ['seed','maxW','motionShare','readoutShare','motionRatio','readoutRatio','totalRatio','check']))
