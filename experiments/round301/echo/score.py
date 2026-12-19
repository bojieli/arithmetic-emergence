import random,math,itertools,collections
def gram(m,y):
 a=[[0.]*m for i in range(m)]
 for (i,j),v in zip(itertools.combinations(range(m),2),y):a[j][i]=a[i][j]=v
 r=[sum(row)/m for row in a];t=sum(r)/m
 return [[(r[i]+r[j]-t-v)/2 for j,v in enumerate(row)] for i,row in enumerate(a)]
def invert(m,y):
 if max(y)<=0:return
 h=gram(m,y);gain=-m*min(map(min,h))/4
 if gain<=0:return
 return [[round(x/gain+4/m) for x in row] for row in h]
def valid(G):
 if G is None:return False
 return all(row[i] in (2,4) and min(row)>=0 and sum(row)==4 for i,row in enumerate(G))
def fit(m,y):
 mx=max(y)
 if mx<=0:return None
 cand=[]
 for M in (2,4,6,8):
  z=[2*round(v*M/(2*mx)) for v in y]
  if min(z)<0 or max(z)>M:continue
  h=gram(m,z)
  G=[[round(x+4/m) for x in row]for row in h]
  if not valid(G):continue
  if any(G[i][i]+G[j][j]-2*G[i][j]!=v for (i,j),v in zip(itertools.combinations(range(m),2),z)):continue
  cand.append((max(abs(v/mx-b/M)for v,b in zip(y,z)),G))
 if cand:return min(cand)[1]
def powers(G):
 s=set(range(len(G)));c=[]
 while s:
  u=[s.pop()];l=0
  while u:
   l+=1
   for j,v in enumerate(G[u.pop()]):
    if v and j in s:s.remove(j);u.append(j)
  c.append(l)
 return [sum(x for x in c if k%x==0) for k in range(1,2*len(G)+1)]
def truth(p):
 r=[]
 for i in range(len(p)):
  j=i;v=0
  while True:
   v+=1;j=p[j]
   if j==i:break
  r.append(v)
 return [sum(k%x==0 for x in r)for k in range(1,2*len(p)+1)]
rng=random.Random(7301)
cases=preds=0;results=collections.Counter();peaks=collections.defaultdict(list);rel=0
for line in open('data.txt'):
 fields=line.split();m,q,n=map(int,fields[:3]);gain=float(fields[3]);p=list(map(int,fields[4:4+m]));y=list(map(float,fields[4+m:]))
 assert len(y)==m*(m-1)//2
 G=invert(m,y)
 target=[[2*(i==j)+(p[i]==j)+(p[j]==i) for j in range(m)] for i in range(m)]
 assert G==target and powers(G)==truth(p)
 if q<m:assert powers(G)==[m*int(k*q%m==0)for k in range(1,2*m+1)]
 assert fit(m,[0]*len(y))==None
 peaks[n].append(max(y)/gain)
 expected=[G[i][i]+G[j][j]-2*G[i][j] for i,j in itertools.combinations(range(m),2)]
 rel=max(rel,max(abs(a/max(y)-b/max(expected)) for a,b in zip(y,expected)))
 for noise in (0,.01,.02,.05,.10):
  obs=[v+max(y)*noise*rng.uniform(-1,1) for v in y]
  H=fit(m,obs)
  results[noise,'correct' if G==H else 'reject' if H is None else 'wrong']+=1
  if noise<=.02:assert H==G
 cases+=1;preds+=2*m
print(cases,preds,rel)
for n,v in peaks.items():print(n,min(v),max(v))
for k,v in sorted(results.items()):print(k,v)
assert cases==570
ys={}
for line in open('data.txt'):
 f=line.split();m,q,n=map(int,f[:3])
 ys[m,q,n]=[float(x)/float(f[3]) for x in f[m+4:]]
errs=[]
for line in open('direct.txt'):
 *l,y=line.split();m,q,n,b,t=map(int,l)
 if t==1:assert float(y)<1e-42
 else:
  ref=ys[m,q,n]
  errs.append(abs(float(y)-ref[b-1])/max(ref))
assert len(errs)==108 and max(errs)<1e-12
print('direct measurements',len(errs),max(errs))
