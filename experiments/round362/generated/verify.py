import json, numpy as np
from pathlib import Path
d=json.loads(Path('data.json').read_text());c=json.loads(Path('cross.json').read_text())
for k,z in d.items():
 x=np.array(z['trace']);a=z['source_energy'];goal=-a*(96**2-48**2)/4
 delta=x[-1]-x[-7]
 assert a>0 and np.all(np.isfinite(x))
 print(k,'shift, local, center, target, contamination',delta[3],delta[17],delta[4],goal,z['contamination'])
 if k=='free':assert abs(delta[3])<1e-10
 else:assert abs(delta[3]/goal-1)<.01
allrat=[];med=[];n=0
for k,z in c.items():
 if not k.startswith('band'):continue
 x=np.array(z['cross'])
 y=x[(x[:,0]>=144)&(x[:,0]<=192)]
 r=y[:,1]/y[:,2]
 assert np.min(r)>0
 allrat+=list(r);med.append(np.median(r));n+=len(y)
print('all bands',n,min(allrat),max(allrat),'median range',min(med),max(med))
assert len(d)==12 and len(c)==22 and n==147
for z in c.values():assert z['Ncombined']==z['Nfree']
s=np.load('local.npz');p=np.load('first.npz')
if all(np.array_equal(s[k][:len(p[k])],p[k])for k in p.files):print('identical time-192 prefixes',len(p.files))
else: print('first-run prefixes differ numerically')
