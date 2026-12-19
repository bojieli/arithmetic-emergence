from pathlib import Path
import sys,os
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
data=json.loads((here/'data.json').read_text())
prior=json.loads((here/'../../round149/speed/data.json').read_text())
track=lambda d,a,k:next(r[:301]for j,r in d if j[2]==a and j[6]==.032 and j[-1]==k)
ref=angle(track(prior,-1,0))
def lag(r):return [.1*i-age(ref,p)for i,p in enumerate(angle(r))]
def label(r):
 y=[x.copy()for x in r]
 for x in y:
  for i in [11,16,21]:x[i]/=1024
 h=[aperture(x,0)[1]for x in y]
 return first(h,3)[1]
get=lambda k,a,b:next(r for j,r in data if j[2:4]==[a,b] and j[-3]==k)
out=[]
old=json.loads((here/'../../round152/asymmetric/results.json').read_text())
for k in [-.075,.05,-.05,.1,-.1]:
 base=lag(get(k,-1,-1)[:301])[-1]
 shift=lambda a,b:lag(get(k,a,b)[:301])[-1]-base
 for a,b in [(0,4),(4,1),(3,2)]:
  A,B,C=shift(a,-1),shift(-1,b),shift(a,b)
  if k==-.075:assert C==next(t[5]for t in old if t[:5]==[a,b,k,.5,1.5])
  out.append([k,a,b,A,B,C,(C-A-B)/C,*[label(get(k,x,y)) for x,y in [(a,-1),(-1,b),(a,b)]]])
json.dump(out,open(here/'results.json','w'))
print('worst residual',max(abs(x[6])for x in out),'labels',sum(x[-1]==x[1]*x[2]%5 for x in out),'singles silent',sum(v==5 for x in out for v in x[7:9]))
for k in [.05,.1]:
 for b in [4,1,2]:
  val=lambda t:next(x[4] for x in out if x[0]==t and x[2]==b)
  print(k,b,val(-k),val(k),val(-k)/val(k))
ref=angle(next(r for j,r in prior if j[2]==-1 and j[6]==.032 and j[-1]==0))
assert all(x<y for x,y in zip(ref,ref[1:]))
def later(k,b):
 r=get(k,-1,b)[:381]
 ph=angle(r)
 assert all(x<y for x,y in zip(ph,ph[1:])) and ph[-1]<=ref[-1] and min(ph[260:])>=ref[0]
 return lag(r)
history=[]
for k in [.05,.1]:
 for b in [4,1,2]:
  plus,minus,cp,cm=[later(t,x)for x in [b,-1]for t in [k,-k]]
  for i in range(260,381,20):
   row=[k,b,i/10,plus[i]-cp[i],minus[i]-cm[i],min(get(t,-1,b)[i][6]for t in [k,-k])]
   history.append(row)
   if b==4:print(*row)
json.dump(history,open(here/'history.json','w'))
