from pathlib import Path
import json
from itertools import islice
def score(lines,F,speed0):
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
 assert len(data)==150 and all(len(v)==600 for v in data.values())
 def slope(r):
  c=(len(r)-1)/2
  return sum((i-c)*x for i,x in enumerate(r))/sum((i-c)**2 for i,x in enumerate(r))
 def rate(r):
  crosses=[j+r[j-1][0]/(r[j-1][0]-r[j][0]) for j in range(60,600) if r[j-1][0]<0<=r[j][0]]
  assert len(crosses)>=10
  return 5/slope(crosses)
 out=[]
 for v in [speed0]:
  for a in range(5):
   for b in range(5):
    d=data[v,0,a,b];blank=data[v,1,a,b]
    speed=5*slope([x[1] for x in d[59:]])
    predicted=sqrt(1-speed**2/1.01)
    errors=[rate(data[v,m,a,b])/rate(data[0,m,a,b])/predicted-1 for m in [0,5]]
    spatial=[]
    for i in range(239,300):
     _,shift,hit,l,tot,f,g=d[i]
     spatial.append(hit and abs(shift)>10 and l>max(tot/2,2*f,2*g,blank[i][3]))
    out.append(dict(v=v,a=a,b=b,speed=speed,predicted=predicted,error=errors[0],control=errors[1],clock=abs(errors[0])<=.001,correct=sum(x[2] for x in d),spatial=sum(spatial),both=all(spatial) and abs(errors[0])<=.001))
  s=out[-25:]
  print(v,s[0]['speed'],s[0]['control'],min(r['error'] for r in s),max(r['error'] for r in s))
  print('clock hits spatial full_spatial both',sum(r['clock'] for r in s),sum(r['correct'] for r in s),sum(r['spatial'] for r in s),sum(r['spatial']==61 for r in s),sum(r['both'] for r in s))
 diffs=[max(d)-min(d) for a in range(5) for d in zip(*[[row[0] for row in data[speed0,0,a,b]] for b in range(5)])]
 print('largest b spread',max(diffs))
 return dict(scores=out,spread=max(diffs))

with Path('samples.txt').open() as f:
 result={age:score(islice(f,90000),4,v) for age,v in [(56.6,.35),(60.6,.23),(57.8,.40)]}
 assert not f.readline()
ref=json.loads(Path('../../round70/phase/results.json').read_text())['rows']
for age,g in result.items():
 for x in g['scores']:
  if x['b']==1 and x['a']<=2:
   r=next(y for y in ref if y['v']==x['v'] and y['age']==age and y['a']==x['a'])
   assert r['error']==x['error'] and r['passed']==x['both']
Path('results.json').write_text(json.dumps(result,indent=1))
