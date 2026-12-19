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
 u=x['late']['W'];y=x['late']['phase']/base['late']['phase']
 z=np.sqrt(1-u*u);err=y/z-1;scale=(z-y)/(1-z)
 print(n,*np.round([u,y,z,err,scale,x['core'],x['width_ratio'],x['balance'],x['damping_margin'],x['late']['point']/base['late']['point'],x['late']['demod']/base['late']['demod'],x['first']['W']],7),x['moving'] and x['core']>.8 and x['width_ratio']<1.5 and abs(err)<.01 and abs(scale)<.1 and x['damping_margin']>0)
print('sampled excursions and final weighted J ratio')
for n in a:
 z=np.loadtxt(n+'.dat')
 J=z[:,33]+2*z[:,34]
 print(n,z[:,27:29].max(axis=0),J[-1]/J[0])
