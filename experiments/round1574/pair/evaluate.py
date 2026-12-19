from pathlib import Path
import csv,json
rows=[]
for row in csv.DictReader(open('../../round1573/readout/summary.csv')):
 h,d,seed=row['h'],row['dt'],row['seed']
 paths=list(Path('results').glob(f'*/1.25_{h}_{d}_3_32_{seed}.json'))
 if not paths:continue
 path,=paths
 r=json.loads(path.read_text())
 assert abs(r['original'][2]-float(row['motionRatio']))<1e-5
 assert abs(r['total'][2]-float(row['totalRatio']))<1e-5
 out=dict(h=h,dt=d,seed=seed,maxU=max(r['peaks']),minimum=min(r['mins']),seriesValid=max(r['peaks'])<1)
 for label in ['total','original','phase','amplitude','pair','series']:
  for name,v in zip(['LinearError','CorrectionError','Ratio'],r[label]):out[label+name]=v
 rows.append(out)
print(len(rows),'of 24 triples')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'])==key]
  print(key,len(g),'phase better, pair halves error',sum(r['phaseCorrectionError']<r['amplitudeCorrectionError'] for r in g),sum(r['pairRatio']<=.5 for r in g))
  for r in g:print(*(r[k] for k in ['seed','maxU','minimum','originalRatio','phaseRatio','amplitudeRatio','pairRatio','seriesRatio','totalRatio']))
