from pathlib import Path
import sys,os
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
data=json.loads((here/'data.json').read_text())
prior=json.loads((here/'../../round149/speed/data.json').read_text())
track=lambda d,a,k:next(r[:301]for j,r in d if j[2]==a and j[6]==.032 and j[-1]==k)
ref=angle(track(prior,-1,0))
def lag(r):return [.1*i-age(ref,p)for i,p in enumerate(angle(r))]
bias=lag(track(prior,2,0))
get=lambda a,b,k,u:next(r for j,r in data if j[2:4]==[a,b] and j[-2:]==[k,u])
assert get(2,2,0,1)[:301]==track(prior,2,0)
def label(r):
 y=[x.copy()for x in r]
 for x in y:
  for i in [11,16,21]:x[i]/=1024
 h=[aperture(x,0)[1]for x in y]
 return first(h,3)[1]
out=[]
for k in [0,.0875]:
 base=lag(get(-1,-1,k,1)[:301])
 for u in [.5,.75,1,1.25,1.5]:
  r=[get(a,b,k,u)for a,b in [(2,-1),(-1,2),(2,2)]]
  A,B,C=[[x-y for x,y in zip(lag(t[:301]),base)]for t in r]
  res=[x-y-z for x,y,z in zip(C,A,B)]
  pred=[x-y*u*u for x,y in zip(C,bias)]
  rec=[k,u,A[-1],B[-1],C[-1],res[-1]/C[-1],pred[-1]/C[-1],max(map(abs,res[150:])),max(map(abs,pred[150:])),*[label(t)for t in r]]
  out.append(rec)
  print(*[round(x,7) if x!=None else '-' for x in rec])
json.dump(out,open(here/'results.json','w'))
