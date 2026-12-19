"""Hold out both moving massive frequencies. Use rest and neutral measurements alone."""
from pathlib import Path
import json,sys
src=Path('../../round250/projector').resolve()
sys.path.insert(0,str(src))
from model import profile
out=[]
for method in ['direct','tangent']:
 data=json.loads((src/(method+'.json')).read_text())
 for d,law in sorted({(x['d'],x['law'])for x in data}):
  def w(r,j):return profile(d,r,j)[2]*d/.8
  def response(r,j):return next(x['alpha'] for x in data if (d,law,r,j)==(x['d'],x['law'],x['r'],x['j']))/w(r,j)
  for r,j in [(1,17),(2,19)]:
   zero=response(r,0)
   light=response(0,3)/zero
   observed=response(r,j)/zero
   fraction=(w(r,0)/w(r,j))**2
   forecast=fraction+(1-fraction)*light
   row=dict(method=method,d=d,law=law,r=r,rest=zero,light=light,observed=observed,fraction=fraction,forecast=forecast,error=observed-forecast)
   out.append(row)
   if d==64:print(method,law,r,light,observed,forecast,observed-forecast)
assert len(out)==36
for x in out:
 if x['d']==64:
  if x['law']=='split':assert x['error']<-.79
  else:assert abs(x['error'])<.001
Path('results.json').write_text(json.dumps(out,indent=1))
