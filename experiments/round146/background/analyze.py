from pathlib import Path
import os,sys
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
from score import *
rows=json.loads((here/'pairs.json').read_text())
out={}
for g in (0,.001,.032):
 ref=angle(next(r for j,r in rows if j[4]==0 and j[6]==(g or .001)))
 for mult in [1,1024]:
  group=[]
  for j,r in rows:
   if j[4]==0 or j[6]!=g:continue
   v=[x.copy()for x in r]
   for x in v:
    for i in [11,16,21]:x[i]/=mult
   z=summarize(j,v,ref)
   group.append(z)
  out[f'{g}_{mult}']=group
  for ch in range(2):
   for typ in [False,True]:
    part=[z for z in group if (z['want']==5)==typ]
    if not part:continue
    n=[z['normal'][ch]for z in part]
    print(g,mult,'neutral'if ch else 'clock','control' if typ else 'active',len(part),'joint',sum(passing(z,'normal',ch) for z in part),'correct first',sum(u['label']==z['want'] for u,z in zip(n,part)),'any wrong',sum(u['wrong']>0 for u in n),'wrong singles',sum(u['wrong']for u in n))
(here/'analysis.json').write_text(json.dumps(out))
