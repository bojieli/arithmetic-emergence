from solve import solve
from trial import trial
import json
from pathlib import Path
rows=[]
for f in (2,1.02,1.2,4):
 t=trial(f)
 print('f',f,'trial E',t['E'])
 for h in (.04,.02,.01,.005,-.01):
  a=solve(f,h) if h>0 else solve(f,-h,-12,11)
  rows.append(a)
  print(h,*[round(a[k],10)for k in ('E','flux','rms','radial','slope','angular2','translation') if k!='translation'],a['translation'][0])
  assert a['E']<t['E'] and abs(a['mass']-t['M'])<1e-8 and abs(a['flux']-a['balance'])<1e-8 and abs(a['E']+a['V'])<1e-7
Path('results.json').write_text(json.dumps(rows,indent=1))
