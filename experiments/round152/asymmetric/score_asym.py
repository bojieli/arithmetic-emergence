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
old=json.loads((here/'../../round151/strength/results.json').read_text())
A,B=next(x[2:4]for x in old if x[:2]==[0,1])
out=[]
for j,r in data:
 a,b=j[2:4];k,u,v=j[-3:]
 if a<0:continue
 base=next(t for m,t in data if m[2]==-1 and m[-3]==k)
 measured=lag(r[:301])[-1]-lag(base[:301])[-1]
 predictions=[A*u*u+B*v*v,(A+B)*(u*u+v*v)/2,(A+B)*(u*u+5*v*v)/6]
 out.append([a,b,k,u,v,measured,label(r),label(r)==a*b%5,*[x/measured-1 for x in predictions]])
json.dump(out,open(here/'results.json','w'))
print('labels',sum(r[7]for r in out),len(out))
for i in [8,9,10]:
 print(i,sum(abs(r[i])<=.05 for r in out),max(abs(r[i])for r in out),sum(abs(r[i])for r in out)/len(out))
