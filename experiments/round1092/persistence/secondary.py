import numpy as np,csv
from pathlib import Path
def slope(a):
 t=np.arange(len(a));t=t-t.mean();return t@a/(t@t)
rows=[]
for row in csv.DictReader(open('pairs.csv')):
 key=[row[k] for k in ('family','case','h','dt')]
 def load(mode,dir):return np.load(f'{dir}/{key[0]}_{mode}_{key[1]}_900_{key[2]}_{key[3]}.npz')
 a,b=[load(k,'compact')['data'][0] for k in ('rest','motion')]
 r=[]
 for l in range(200,900,100):
  f=slice(l,l+101);v=slope(b[0,f]);q=slope(b[2,f])/slope(a[2,f])
  r.append((q-np.sqrt(1-v*v))*1.e6 if abs(v)<1 else np.nan)
 m=np.max(np.abs(r));vals=dict(**{k:row[k] for k in ('family','case','h','dt','loc_pass','usable','ppm')})
 for l,y in enumerate(r):vals[f'bin{l}']=y
 vals['largest']=m
 for th in (100,500,1000):vals[f'pass{th}']=int(m<=th and int(row['usable']))
 try:
  aa,bb=[load(k,'aux') for k in ('rest','motion')]
 except FileNotFoundError:continue
 u=float(bb['v']);x=float(bb['robust'])
 vals.update(energy_v=u,robust_v=x,energy_ppm=float((bb['rate']/aa['rate']-np.sqrt(1-u*u))*1e6),mixed_ppm=(float(row['moving'])/float(row['rest'])-np.sqrt(1-u*u))*1e6,energy_min_amp=min(float(z['amp']) for z in (aa,bb)))
 print(*key,'bins',np.round(r,2),'energy ppm',round(vals['energy_ppm'],2),'partial',round(vals['mixed_ppm'],2))
 rows.append(vals)
if rows:
 with open('secondary.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for th in (100,500,1000):
  for name in ('nonboost','boost'):
   d=[q for q in rows if (q['h'],q['dt'])==('1.25','0.05') and (q['case']=='B')==(name=='boost')]
   print(name,th,'all, localized, usable, uniform, both',len(d),sum(int(q['loc_pass']) for q in d),sum(int(q['usable']) for q in d),sum(q[f'pass{th}'] for q in d),sum(q[f'pass{th}']*int(q['loc_pass']) for q in d))
