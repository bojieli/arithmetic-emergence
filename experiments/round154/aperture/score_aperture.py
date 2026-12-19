import json,math
from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
archive=json.load(open('../../round153/direction/data.json'))
raw=json.load(open('data.json'))
def phases(r,i):
 x=angle([w[:8]+[w[66+2*i]]for w in r])
 assert min(w[67+2*i]for w in r)>1e-6
 assert all(b>a for a,b in zip(x,x[1:]))
 return x
for j,r in raw:
 if j[11]:
  assert [x[:66]for x in r]==next(t for a,t in archive if a==j[:-1])
 assert all(x[66]==x[8]for x in r)
 if j[3]<0 and j[11]:assert all(x[66:74]==x[74:82]for x in r)
ref=[phases(raw[-1][1],i)for i in range(4)]
def times(k,b,i):
 r=next(r for j,r in raw if j[11]==k and j[3]==b)
 return [age(ref[i%4],p)for p in phases(r[:381],i)]
out={}
for k in [.05,-.05,.1,-.1]:
 v=out[k]=[[a-b for a,b in zip(times(k,-1,i),times(k,4,i))]for i in range(8)]
 print(k,*[round(x[300],8)for x in v])
for k in [.05,.1]:
 for t in [280,300,320,380]:
  print(k,t,*[round((x[t]-y[t])*1e6,2)for x,y in zip(out[k],out[-k])])
for i in range(8):print(i,max(abs(a[i][300]/a[0][300]-1)for a in out.values()))
json.dump(out,open('results.json','w'))
