from pathlib import Path
from collections import Counter
import os,sys
out=Path.cwd()
os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
r=json.load(open('primary.json'))[0][1];ref=angle(r)
rows=json.load(open(out/'noise.json'))
results=[summarize(j,r,ref) for j,r in rows]
for noise in [1e-15,1e-13,1e-11]:
 for i in range(2):
  for tag,a,g in [('active',2,.001),('off',2,0),('empty',-1,.001)]:
   z=[x for x in results if x['job'][-2]==noise and x['job'][2]==a and x['job'][6]==g]
   assert len(z)==3
   u=[x['normal'][i]for x in z]
   print(noise,i,tag,'pass',sum(passing(x,'normal',i)for x in z),'correct first',sum(x['label']==z[0]['want']for x in u),'wrong singles',[x['wrong']for x in u],'labels',[x['label']for x in u])
(out/'results.json').write_text(json.dumps(results))
