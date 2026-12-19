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
small=json.load(open('../../round154/aperture/data.json'))
for (j,r),(a,t) in zip(raw,small,strict=True):
 assert j==a
 for x,y in zip(r,t,strict=True):
  assert x[:66]==y[:66] and x[66:68]==y[72:74] and x[76:78]==y[80:82]
eta=1+.04*(.2*math.log(84.79318771573914)-.8)
c=(1+1/eta)/2*math.sqrt((1+eta**2)/2*(1+.20890894205034952))
get=lambda k,b:next(r for j,r in raw if j[11]==k and j[3]==b)
ref=[phases(raw[-1][1],i)for i in range(5)]
def times(k,b,i):
 return [age(ref[i%5],p)for p in phases(get(k,b)[:381],i)]
def arrival(k,b,i,n,m):
 pos=get(k,-1 if i>=5 else b)
 center=2400+pos[n][4]/.025
 left=math.floor(center)-80-20*(i%5)
 right=math.ceil(center)+80+20*(i%5)
 receiver=2400+pos[m][4]/.025
 return .025*max(abs(left-receiver),abs(right-receiver))<=c*(m-n)*.1
def ready(k,i,n,m):return all(arrival(q,b,i,n,m)for q in [k,-k]for b in [-1,4])
out=[]
for k in [.05,.1]:
 for i in range(10):
  pp,pc,mp,mc=[times(q,b,i) for q in (k,-k) for b in (4,-1)]
  gap=lambda n:pc[n]-pp[n]-(mc[n]-mp[n])
  latest=next(n for n in range(300,-1,-1)if ready(k,i,n,300))
  first=next(m for m in range(300,401)if ready(k,i,300,m))
  rec=[k,'fixed'if i>=5 else 'tracked',2+.5*(i%5),gap(300),latest/10,gap(latest),first/10]
  print(*[round(v,8)if type(v)==float else v for v in rec])
  out.append(rec)
json.dump(out,open('results.json','w'))
