import sys,os
from pathlib import Path
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
import score as base
from score import *
def match(x,k):
 site,C,Z=aperture(x,k)
 return site,C if C==Z else 5,Z
base.aperture=match
reference=json.load(open(here.parent/'spectrum/waves.json'))
out={}
for name,file in [('random',here/'../../round146/background/pairs.json'),('single',here.parent/'spectrum/waves.json'),('mixed',here/'mix.json')]:
 data=json.load(open(file))
 for g in [0,.001,.032]:
  ref=angle(next(t for j,t in reference if j[4]==0 and j[6]==g))
  for mult in [1,1024]:
   info=[]
   for j,r in data:
    if j[4]==0 or j[6]!=g:continue
    v=[x.copy()for x in r]
    for x in v:
     for i in [11,16,21]:x[i]/=mult
    z=summarize(j,v,ref)
    info.append(z)
   out[name+str(g)+'_'+str(mult)]=info
   for null in [False,True]:
    part=[z for z in info if (z['want']==5)==null]
    if not part:continue
    cnt=Counter()
    for z in part:
     w=z['normal'][0]
     cnt['pass']+=passing(z);cnt['anywrong']+=w['wrong']>0
     cnt['correct' if w['label']==z['want'] else 'blank' if w['label']==5 else 'wrong']+=1
    print(name,g,mult,'null' if null else 'active',len(part),dict(cnt))
(here/'agreement.json').write_text(json.dumps(out))
