from pathlib import Path
import json
def keyed(d):
 rows={(r['stride'],r['site'],r['sign']):r for r in d['rows']}
 assert len(rows)==len(d['rows'])==18
 return rows
for f in sorted(Path('results').glob('*/*.out')):
 h,dt,a=f.stem.split('_')
 d=json.loads(f.read_text())
 rows=keyed(d)
 def summary(s):
  group=[r for (stride,site,sign),r in rows.items() if stride==4 and bool(sign)==s]
  return [max(r[k] for r in group) for k in ['rates','pairs','peak','spread']]
 print(f.stem,'valid',all(r['valid'] for r in rows.values()),'rest',summary(False),'pulse',summary(True))
 if a=='100':
  paths=list(Path('../..').glob(f'round1814/*/results/*/{h}_{dt}_0.out'))
  if not paths:continue
  assert len(paths)==1
  control=keyed(json.loads(paths[0].read_text()))
  assert all(r['valid']==control[k]['valid'] and r['passed']==control[k]['passed'] for k,r in rows.items())
  print('R1814 maximum rate delta ppm',max(abs(r[v]-control[k][v]) for k,r in rows.items() for v in ['rates','pairs']))
 if a=='0' and (h,dt)==('0.125','0.0625'):
  lines=Path('../../round1817/zero/summary.txt').read_text().splitlines()
  assert len(lines)==9
  errors=[]
  for l in lines:
   w=l.split()
   r=rows[4,int(w[3]),['0','.08','-.08'].index(w[2])]
   assert r['valid']==(w[4]=='True') and r['passed']==(w[5]=='True')
   errors.extend([abs(r['rates']-float(w[8])),abs(r['pairs']-float(w[9]))])
  print('R1817 maximum rate delta ppm',max(errors))
