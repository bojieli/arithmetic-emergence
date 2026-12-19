from pathlib import Path
import sys,os
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
data=json.loads((here/'data.json').read_text())
prior=json.loads((here/'../../round149/speed/data.json').read_text())
track=lambda d,a,k:next(r[:301]for j,r in d if j[2]==a and j[6]==.032 and j[-1]==k)
ref=angle(track(prior,-1,0))
assert track(prior,-1,0)==track(data,-1,0)
def lag(r):return [.1*i-age(ref,p)for i,p in enumerate(angle(r))]
bias=lag(track(prior,2,0))
out=[]
for j,r in data:
 a,b,k=j[2],j[3],j[-1]
 if a<0:continue
 t=r[:301]
 v=[(y[4]-x[4])/.1/c for x,y in zip(t,t[1:])]
 D=list(accumulate((.1*u*u/(1+math.sqrt(1-u*u))for u in v),initial=0.))
 Q=list(accumulate((.05*u*u for u in v),initial=0.))
 corr=[x-y for x,y in zip(lag(t),bias)]
 residual=[x-y for x,y in zip(corr,lag(track(data,-1,k)))]
 y=[x.copy()for x in r]
 for x in y:
  for i in [11,16,21]:x[i]/=1024
 h=[aperture(x,0)[1]for x in y]
 i,p=first(h,3)
 out.append([a,b,k,residual[-1],max(map(abs,residual[150:])),p,p==a*b%5,*[[(x-y)**2 for x,y in zip(corr,w)][150:]for w in [D,Q]]])
json.dump(out,open(here/'results.json','w'))
m=[x for x in out if x[2]]
print('labels',sum(x[6]for x in out),'of',len(out))
for i in [3,4]: print('max',max(abs(x[i])for x in m),'pass',sum(abs(x[i])<.00025 for x in m),len(m))
for i in [7,8]:print('endpoint,history',math.sqrt(sum(x[i][-1]for x in m)/len(m)),math.sqrt(sum(sum(x[i])for x in m)/(151*len(m))))
