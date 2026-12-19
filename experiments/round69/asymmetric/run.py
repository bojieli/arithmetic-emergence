from pathlib import Path
import json
from itertools import islice
def score(lines,F,speeds):
 from pathlib import Path
 from math import sqrt,remainder,tau
 from cmath import phase
 from statistics import mean
 import json
 data={}
 for l in lines:
  v,u,N,m,t,a,b,o,c,x,y,tot,local,fixed,mirror=map(float,l.split())
  r=data.setdefault((v,m,a,b),[])
  assert t==len(r)+1 and N==1500*F
  Z=complex(x,y)
  hit=abs(Z)>1e-24 and 3*round(phase(Z)*5/tau)%5==a*b%5
  r.append((u,remainder(c-o,N*.2/F),hit,local,tot,fixed,mirror))
 assert len(data)==9*(len(speeds)+1) and all(len(v)==600 for v in data.values())
 def slope(r):
  c=(len(r)-1)/2
  return sum((i-c)*x for i,x in enumerate(r))/sum((i-c)**2 for i,x in enumerate(r))
 def rate(r):
  crosses=[j+r[j-1][0]/(r[j-1][0]-r[j][0]) for j in range(60,600) if r[j-1][0]<0<=r[j][0]]
  assert len(crosses)>=10
  return 5/slope(crosses)
 out=[]
 for v in speeds:
  for a in range(3):
   for b in [1]:
    d=data[v,0,a,b];blank=data[v,1,a,b]
    speed=5*slope([x[1] for x in d[59:]])
    predicted=sqrt(1-speed**2/1.01)
    errors=[rate(data[v,m,a,b])/rate(data[0,m,a,b])/predicted-1 for m in [0,5]]
    spatial=[]
    for i in range(239,300):
     _,shift,hit,l,tot,f,g=d[i]
     spatial.append(hit and abs(shift)>10 and l>max(tot/2,2*f,2*g,blank[i][3]))
    out.append(dict(v=v,a=a,b=b,speed=speed,predicted=predicted,error=errors[0],control=errors[1],clock=abs(errors[0])<=.001,correct=sum(x[2] for x in d),spatial=sum(spatial),both=all(spatial) and abs(errors[0])<=.001))
  s=out[-3:]
  print(v,s[0]['speed'],s[0]['control'],min(r['error'] for r in s),max(r['error'] for r in s))
  print('clock hits spatial full_spatial both',sum(r['clock'] for r in s),sum(r['correct'] for r in s),sum(r['spatial'] for r in s),sum(r['spatial']==61 for r in s),sum(r['both'] for r in s))
 return out

with Path('samples.txt').open() as f:
 results={age:score(islice(f,n*5400),4,[.23,.27,.35,-.35,.40,.45] if age==60 else [.23,.35]) for age,n in [(60,7),(54,3),(66,3)]}
 assert not f.readline()
for age,r in results.items():
 print(age,[(x['v'],x['a'],x['spatial']) for x in r])
ref=json.loads(Path('../../round68/isolate/results.json').read_text())['4']
for x in results[60]:
 if x['v']==.35:
  y=next(y for y in ref if x['a']==y['a'] and y['b']==1)
  assert x==y
Path('results.json').write_text(json.dumps(results,indent=1))
