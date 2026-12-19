from run import inspect
import json,numpy as np
from pathlib import Path
a={}
for p in sorted(Path('.').glob('t*.json')):
 x,_=inspect(json.loads(p.read_text()))
 a[p.stem]=x
for n,x in a.items():
 if x['k']==0:continue
 base=a[n.rsplit('_',1)[0]+'_0']
 u=x['late']['W'];phi=x['late']['phase']/base['late']['phase']
 err=phi/np.sqrt(1-u*u)-1
 print(n,*np.round([u,phi,err,x['core'],x['width_ratio'],x['balance'],x['damping_margin']],7),x['moving'] and x['core']>.8 and x['width_ratio']<1.5 and abs(err)<.01)
