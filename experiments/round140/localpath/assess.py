import json, math, os
from bisect import bisect_left
from itertools import accumulate
def detect(row,i):
 z=row[10+3*i:13+3*i]
 return int(z[0]) if len(set(z))==1 else 5
def first(v,k):
 return next(((i,v[i])for i in range(k-1,len(v))if v[i]!=5 and len(set(v[i-k+1:i+1]))==1),(-1,5))
def angle(r):
 return list(accumulate((-math.remainder(y[8]-x[8],math.tau)for x,y in zip(r,r[1:])),initial=0))
def age(v,h):
 j=max(1,bisect_left(v,h))
 if j==len(v) or h<0:raise ValueError('unavailable age')
 return .1*(j-1+(h-v[j-1])/(v[j]-v[j-1]))
def clock(r,rest):
 eta=1+.04*(.2*math.log(84.79318771573914)-.8)
 c=(1+1/eta)/2*math.sqrt((1+eta**2)/2*(1+.20890894205034952))
 v=[(y[4]-x[4])/.1/c for x,y in zip(r,r[1:])]
 tau=list(accumulate((.1*math.sqrt(1-b*b) for b in v),initial=0))
 t=[age(rest,h)for h in angle(r)]
 return v,tau,t
data=json.load(open('results.json'))
if os.path.exists('extended.json'):data+=json.load(open('extended.json'))
rest=angle(next(r for j,r in data if j[4]==0))
assert all(x<y for x,y in zip(rest,rest[1:]))
out=[]
for j,r in data:
 _,q,a,b,s,l,g,*_=j
 target=q*a*b%5 if min(a,b)>=0 and g else 5
 v,tau,t=clock(r,rest)
 tr=[first([detect(x,i)for x in r],3) for i in range(3)]
 n=tr[0][0]
 def metrics(u):
    return dict(time=r[u][0],estimated=t[u],expected=tau[u],error=max(abs(x-y)for x,y in zip(t[:u+1],tau[:u+1]))/tau[u],enclosed=r[u][6],intensity=r[u][7],relativePeak=r[u][20],distance_to_peak=abs(r[u][4]-r[u][5]),x=r[u][4],xglobal=r[u][19])
 z=dict(singles=sum(detect(x,0)!=5 for x in r),wrong=sum(detect(x,0) not in (5,target) for x in r),launch=j,target=target,trigger=tr,first=first([detect(t,0) for t in r],1),event=metrics(n)if n>0 else None,
        t20=metrics(200),end=metrics(340),speed=[min(v),max(v)],microspeed=r[-1][22:24],qmin=r[-1][24],balance=r[-1][21],
        minimumAmplitude=min(t[9] for t in r)/r[0][9],peakFraction=min(t[20]for t in r),maxglobaldifference=max(abs(t[19]-t[4]) for t in r),
        drift=max(abs(t[2]/r[0][2]-1) for t in r),negative=max(t[3]for t in r),minRotation=min(y-x for x,y in zip(angle(r),angle(r)[1:])))
 print(a,b,s,g,target,tr,'speed',*(round(u,5)for u in z['speed']),'peakMin',round(z['peakFraction'],5),'end',round(z['end']['error'],6),'event',({k:round(u,6) for k,u in z['event'].items()} if z['event'] else None))
 out.append(z)
json.dump(out,open('summary.json','w'),indent=1)
