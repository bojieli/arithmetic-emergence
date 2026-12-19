import math,cmath,sys,json,gzip
from collections import Counter
from pathlib import Path
delta=math.tau/5
def read(file):
 r=json.load(gzip.open(file))
 assert len(r)==861 and all(len(x)==61 for x in r)
 return r
def bins(x,kind):
 if kind in (0,1):
  return [(x[i+2],complex(x[i],x[i+1]))for i in range(10+kind*15,25+kind*15,5)]
 if kind in (2,3,4):
  return [(x[i],complex(x[i+1],x[i+2]))for i in ([45],[48],[52,55,58])[kind-2]]
 if kind==5:
  return [(x[40],complex(x[46]+x[49],x[47]+x[50]))]
def classify(m,z):
 return 3*round(cmath.phase(z*z)/delta)%5 if m>=1e-6 and abs(z)>1e-12*m else 5
def agree(xs):return xs[0] if len(set(xs))==1 else 5
def events(r,kind):
 u=[[classify(m,z)for m,z in bins(x,kind)]for x in r]
 a=[agree(y)for y in u]
 t=[agree(a[i-2:i+1]) if i>=3 else 5 for i in range(len(a))]
 return u,a,t
def count(r,kind,goal):
 u,a,t=events(r,kind)
 def period(start,end):
  def grade(s):return [sum(x!=5 for x in s),sum(x!=5 and x!=goal for x in s)]
  hit=[i for i in range(start,end)if t[i]!=5]
  modes=[min(abs(z)/m for m,z in bins(x,kind))for x in r[start:end]]
  return dict(single=grade([x for y in u[start:end]for x in y]),one=grade(a[start:end]),triple=grade(t[start:end]),peak=max(modes),first=next((i+340 for i in hit),None),last=next((i+340 for i in hit[::-1]),None),hist=dict(Counter(t[start:end])))
 return [period(start,end)for start,end in [(1,161),(161,461),(461,661),(661,861)]]
def first(test):return next((t+340 for t,x in enumerate(test)if x),None)
def compare(a,b):
 def effect(kind):
  ta,tb=events(a,kind)[2],events(b,kind)[2]
  return [sum(x!=y for x,y in zip(ta,tb)),first(x!=y for x,y in zip(ta,tb)),max(abs(u[1]/u[0]-v[1]/v[0])for x,y in zip(a,b)for u,v in zip(bins(x,kind),bins(y,kind)))]
 return dict(dt=[effect(k)for k in range(6)],dx=max(abs(x[4]-y[4])for x,y in zip(a,b)),firstdx=first(abs(x[4]-y[4])>.0125 for x,y in zip(a,b)),dpower=max(abs(x[7]-y[7])for x,y in zip(a,b)),dhalf=max(abs(x[44]-y[44])for x,y in zip(a,b)))
main={};data={}
for name in sorted(Path('.').glob('d*.gz')):
 k,L,free=map(int,name.stem[1:].split('_'))
 r=read(name);data[k,L,free]=r
 res=main[name.stem]=dict(counts=[count(r,i,4 if k==3 else 5)for i in range(6)],seam=[first(x[41]>y for x in r)for y in (1e-12,1e-6,.01)],drift=max(abs(x[2]/r[0][2]-1)for x in r))
 print(name.stem,'seam',res['seam'],'Q',res['drift'])
 for n,counts in zip(['center','origin','inside','outside','peak','global'],res['counts']):
  print(n,*('%d/%d@%.2g'%(*z['triple'],z['peak']*1e12)for z in counts), 'last',max([0]+[z['last']for z in counts if z['last']]))
 if (k,L,1-free)in data:print('free',compare(r,data[k,L,1-free]))
 if (k,120,free)in data and L==240:print('size',compare(r,data[k,120,free]))
 if k==3:
  for t in [50,60,70,80,90,100,110,120]:
   x=r[(t-34)*10]
   print('state',t,*('%.5g'%x[i]for i in [4,5,7,41,42,43,44,51]))
  for i in [0,1,2,3,4]:
   u=events(r,i)[2]
   print('hits',i,[(t+340) for t in range(161,861)if u[t]!=5][:8])
if len(data)==12:
 for free in [1,0]:
  a=data[3,240,free];A=data[0,240,free];B=data[9,240,free];c=data[6,240,free]
  for i in [1,5]:
   records=[]
   u=events(a,i)[2]
   for t in range(161,861):
    if u[t]==5:continue
    for (m,z),(_,v),(_,w),(_,q) in zip(*(bins(r[t],i)for r in [a,A,B,c])):
     records.append((abs(v+w-q)/abs(z),classify(m,z-v-w+q)))
   print('overlay',free,i,len(records),max((x[0]for x in records),default=None),Counter(x[1]for x in records))
elif len(sys.argv)==1:raise ValueError('missing data')
Path('results.json').write_text(json.dumps(main,indent=1))
for key,r in data.items():
 k,L,free=key
 if k!=3 or L!=240:continue
 for i in [0,1]:
  u=events(r,i)[2]
  for t in [0,160,360,460,560,660,760,860]:
   x=r[t]
   v=bins(x,i)
   print('tail',free,i,t+340,u[t],min(abs(z)for m,z in v),min(abs(z)/m for m,z in v),max(m/x[40]for m,z in v),min(abs(z)/x[40]for m,z in v))
  fixed=[agree([classify(m0,z)for (m,z),(m0,z0) in zip(bins(x,i),bins(r[160],i))])for x in r]
  valid=[t for t in range(163,861)if agree(fixed[t-2:t+1])!=5]
  print('fixed E50',free,i,len(valid),valid[-1]+340 if valid else None)
 print('half-mass point',min(x[45]/x[40]for x in r),max(x[45]/x[40]for x in r))
if len(data)==12:
 for free in (0,1):
  for k in [3,6]:
   same=all(x[25:40]==y[25:40]for x,y in zip(data[k,120,free],data[k,240,free]))
   print('raw origin identical',k,free,same)
