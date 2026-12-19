import csv,numpy as np
from pathlib import Path
from collections import defaultdict
rows=defaultdict(dict)
for a in csv.DictReader(open('scores.csv')):
 if a['N']=='64' and a['step']=='1':
    key=(a['source'],int(a['D']),float(a['h']),float(a['dt']),int(a['R']))
    rows[key][int(a['j'])]=float(a['matched'])
print('case D h dt n mean sd L8 delta j0 L8-j0 radius100 variation radius112 variation')
for k,v in sorted(rows.items()):
 p,D,h,dt,R=k
 if R!=108:continue
 base=np.array(list(v.values()))
 f=Path(f'../tide/axis_{p}_{D}_9_{h:g}_{dt}.npz')
 forecast=np.load(f)['net'] if f.exists() else np.full(3,np.nan)
 obs=[np.mean(list(rows[k[:-1]+(r,)].values())) for r in (100,108,112)]
 err=np.asarray(obs)-forecast
 print(*k[:-1],len(v),*np.round([base.mean(),base.std(),forecast[1],err[1],v[0],forecast[1]-v[0],err[0]-err[1],err[2]-err[1]],7))
