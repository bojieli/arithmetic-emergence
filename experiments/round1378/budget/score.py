import csv,json
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
rows=[];groups={}
for f in files:
 src=f.parents[1].name
 ref=Path('../../round'+src)/('partition' if src=='1364' else 'factors')/'results'/f.parent.name/f.name
 actual={r['eps']:r for r in json.loads(ref.read_text())['rows'] if r['stop']==15000 and r['noise']==1e-6}
 for x in json.loads(f.read_text()):
  r=actual[x['eps']]
  x['readout']=r['readout']
  x['valid']=bool(r['readout'] and x['closure']<10 and x['sensitivity']<1)

  pct=x.pop('pct')
  x.update(beta=(pct if pct<=100 else pct-100)/100,arm='both' if f.parents[1].name=='1364' else 'central' if pct<100 else 'ordinary')
  if x["valid"]:groups.setdefault((x['h'],x['dt'],x['eps'],x['branch'],x['beta']),{})[x['arm']]=x
  rows.append(x)
print(len(files),'of 48 batches')
if rows:
 assert len(rows)==6*len(files)
 print('valid rows',sum(x['valid'] for x in rows),'of',len(rows))
 print('max closure and sensitivity',max(r['closure'] for r in rows),max(r['sensitivity'] for r in rows),'flags',sum(r['closure']>=10 or r['sensitivity']>=1 for r in rows))
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key,g in sorted(groups.items()):
  if key[3]=='pair':print(key,{arm:tuple(round(x[k],3) for k in ['peak','spatial','mean','carrier','others','spatial_max']) for arm,x in g.items()})
