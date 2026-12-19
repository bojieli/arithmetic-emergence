from collections import defaultdict,Counter
from pathlib import Path
import cmath,math,json
def read(v):return round(5*cmath.phase(v)/math.tau)*3%5
def first(series):
 return next((read(v)for v in series if abs(v)>1e-24),None)
g=defaultdict(list)
for j,r in json.load(open('distance.json')):
 d,q,a,b,s,law,gamma,L,p,D=j
 z=[complex(x,y)for t,x,y,*_ in r[::d//8]]
 assert len(z)==20*D+1
 h=[v*v for v in z]
 sm=[sum(h[k-20:k])/math.sqrt(20) for k in range(20,len(h)+1)]
 peak=max(range(len(z)),key=lambda i:abs(z[i]))
 target=a*b%5 if min(a,b)>=0 else None
 g[d,L,D].append((b,target,first(h),first(sm),read(h[peak]),peak*.1,abs(z[peak])*1e12,max(map(abs,sm))**.5*1e12))
for k,r in g.items():
 print(k)
 for i in [2,3,4]:
  print(i,Counter('quiet' if v[1]==v[i]==None else 'false' if v[1]==None else 'correct' if v[1]==v[i] else 'blank' if v[i]==None else 'wrong' for v in r))
 for v in r:
  if v[1]!=None:print(v[:5],*(round(x,5)for x in v[5:]))
