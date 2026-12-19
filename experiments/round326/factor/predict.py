import json,math,kernel,functools
from pathlib import Path
@functools.lru_cache(None)
def calc(params,x,d):
 p=json.loads(params);x=json.loads(x)
 return [kernel.values(p,x,d,n) for n in (12,24)]
pred=[];checks=[]
for src in ('axial','refined','oblique'):
 study=json.loads(Path(src+'.json').read_text())
 for i,x in enumerate(study['cases']):
  if x['sub']!=32 or (src=='oblique' and (x['uy']<=0 or x['D']!=2)):continue
  for d in x['goals']:
   z={k:x[k] for k in ('ws','wp','source','probe','emission','reception','energy','goals')};z['uy']=x.get('uy',0)
   a,b=calc(json.dumps(study['params']),json.dumps(z),int(d))
   checks.append(abs(sum(a)/sum(b)-1))
   pred.append(dict(study=src,i=i,d=int(d),f=x['family'],j=x['j'],L=x['L'],scalar=x['goals'][d]['scalar'],modes=[t/x['L']**2 for t in b]))
check=max(checks)
print(len(pred),check)
assert check<1e-6
Path('predictions.json').write_text(json.dumps(dict(quad=check,rows=pred),indent=2)+'\n')
