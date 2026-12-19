import json,sys,random
from pathlib import Path
from collections import defaultdict,Counter
def dist(x,y):return max(abs(a-b)for a,b in zip(x,y))
groups=defaultdict(lambda:[[],[]]);peak=.0
for line in sys.stdin:
 p=line.split();m,q,n,L,t,a,j=map(int,p[:7]);v=list(map(float,p[7:-1]));peak=max(peak,float(p[-1]))
 assert len(v)==32
 groups[m,q,n,L,t][int(j>=m)].append((a,j%m,v))
rng=random.Random(285001)
def classify(ref,v):
 d={}
 for a,label,z in ref:d[label]=min(d.get(label,10.),dist(z,v))
 s=sorted(d,key=d.get)
 return s[0],d[s[0]],d[s[1]]-d[s[0]]
data=[]
for (m,q,n,L,t),(ref,trial) in groups.items():
 rows=[]
 # q=0 controls use the nominal target ab
 for a,b,v in trial:
  expected=a*b*pow(q or 1,-1,m)%m
  y,err,gap=classify(ref,v)
  raw=dist(v,next(w for u,z,w in ref if u==a and z==expected))
  noisy=[]
  for noise in [1e-10,1e-8,1e-6]:
   yp,_,margin=classify(ref,[x+rng.uniform(-noise,noise) for x in v])
   noisy.append([yp,margin])
  rows.append(dict(a=a,b=b,y=y,e=expected,gap=gap,best=err,raw=raw,noisy=noisy))
 data.append(dict(m=m,q=q,n=n,L=L,t=t,trials=rows))
 print(m,q,n,L,t,len(rows),sum(x['y']==x['e'] for x in rows),sum(x['gap']>1e-11 and x['y']==x['e']for x in rows),min(x['gap'] for x in rows),max(x['raw']for x in rows))
print('peak',peak)
Path('results.json').write_text(json.dumps(data))
