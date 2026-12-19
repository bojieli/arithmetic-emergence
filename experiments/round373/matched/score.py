from run import inspect
from pathlib import Path
import json,numpy as np
d={}
for p in sorted(Path('.').glob('t*.json')):
 r,a,dt,u,j=p.stem.split('_')
 d[r,a,dt,u]=json.loads(p.read_text())
rows=[]
for (r,a,dt,u),x in sorted(d.items()):
 if u=='0':continue
 b,_=inspect(d[r,a,dt,'0'])
 z,_=inspect(x)
 v=z['late']['W']
 ratios=np.array([z['late'][j]/b['late'][j] for j in ('phase','point','demod')])
 err=ratios[0]/np.sqrt(1-v*v)-1
 ok=abs(v-x['target'])<2e-5
 stable=z['core']>.8 and z['width_ratio']<1.5 and z['damping_margin']>0
 print(x['name'],v,*ratios,err,z['core'],z['width_ratio'],v-z['first']['W'],ok,stable)
 if ok:rows.append((int(dt),int(u),int(a),ratios,stable))
for dt in [250,125]:
 for u in [22,31]:
  for typ in ['standard','all','compact']:
   vals=[v for h,k,a,v,s in rows if h==dt and k==u and (typ=='all' or (typ=='standard' and a==10) or (typ=='compact' and s))]
   if len(vals)>1:print(dt,u,typ,len(vals),np.ptp(vals,axis=0))
