import math,json,collections
def detect(row,i):
 z=row[10+3*i:13+3*i]
 return int(z[0]) if len(set(z))==1 else 5
def first(v,k):
 return next(((i,v[i])for i in range(k-1,len(v))if v[i]!=5 and len(set(v[i-k+1:i+1]))==1),(-1,5))
def score(data):
 g=collections.defaultdict(list)
 for j,r in data:
  d,q,a,b,s,l,gam,L,p=j
  label=q*a*b%5 if min(a,b)>=0 and gam else 5
  g[d,s,label!=5].append((label,r))
 for key,rr in g.items():
  print(key,len(rr))
  for i in range(3):
   v=[[detect(x,i)for x in r]for _,r in rr]
   for k in [0,1,3]:
    z=[(64,t[64])if not k else first(t,k)for t in v]
    hit=sum(a==v for (a,_),(_,v)in zip(rr,z))
    t=[n/10 for n,b in z if n>=0 and b!=5]
    print(i,k,'matched',hit,'blank',sum(b==5 for n,b in z),'time',min(t,default=None),max(t,default=None))
  drift=max(abs(x[2]/r[0][2]-1)for _,r in rr for x in r)
  speeds=[(y[4]-x[4])/.1/1.09951 for _,r in rr for x,y in zip(r,r[1:])]
  phases=[-math.remainder(y[8]-x[8],math.tau)for _,r in rr for x,y in zip(r,r[1:])]
  print('drift',drift,'speed',min(speeds),max(speeds),'phase',min(phases),max(phases))
  for m in [3,4,5,6,7,9]:
   t=[x[m]for _,r in rr for x in r];print(m,min(t),max(t),'at 6.4',rr[0][1][64][m])
if __name__=='__main__':score(json.load(open('records.json')))
