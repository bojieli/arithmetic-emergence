import sys
sys.path.insert(0,'../../round139/transport')
from timing import clock,angle
exec(open('score.py').read().split('for threshold in')[0])
rows=json.load(open('power.json'))
rest=angle(next(r for j,r in rows if j[4]==0))
assert all(x<y for x,y in zip(rest,rest[1:]))
for threshold in [1e-12,1e-10]:
 print('Threshold',threshold)
 cts=collections.Counter()
 for j,r in rows:
  _,q,a,b,s,_,g,*_=j
  want=q*a*b%5 if min(a,b)>=0 and g else 5
  z,c=zip(*(extract(x,threshold)for x in r))
  t,z0=first(z);u,c0=first(c)
  if want==5:
   cts['false'if any(i!=5 for i in c)else 'quiet']+=1
   continue
  cts['hit'if c0==want else 'miss' if c0==5 else 'wrong']+=1
  cts['any_wrong']+=any(i!=5 and i!=want for i in c)
  v,tau,time=clock(r,rest)
  assert max(abs(x[2]/r[0][2]-1)for x in r)<1e-9
  if u<0:continue
  err=max(abs(x-y)for x,y in zip(time[:u+1],tau[:u+1]))/tau[u] if all(math.isfinite(x)for x in time[:u+1]+tau[:u+1]) else float('inf')
  ok=max(map(abs,v))<1 and min(r[u][6:8])>=.5 and err<.01 and all(y>x for x,y in zip(angle(r),angle(r)[1:])) and c0==want
  cts['joint']+=ok
  print(a,b,want,z0,c0,t,u,*[round(x,5)for x in r[u][6:8]],round(err,6),ok,'peak',round(r[-1][1],4))
 print(cts)
