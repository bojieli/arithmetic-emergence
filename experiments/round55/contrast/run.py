from pathlib import Path
from decimal import Decimal as D,getcontext
from statistics import median
from math import sqrt,floor,dist
import json
getcontext().prec=42
def mask(x,w):
 return {(i,j,k) for i in range(floor(x)-25,floor(x)+26) for k in range(floor(w)-25,floor(w)+26) for j in range(-25,26) if (i-x)**2+j*j+(k-w)**2<=625.000000001}
def length(x):return sqrt(sum(a*a for a in x))
def decode(x,y,absolute):
 norm=length(x)*length(y)
 if min(length(x),length(y))<1e-12:return None
 score=[sum(x[i]*y[(i-k)%5] for i in range(5))/norm for k in range(5)]
 s=list(map(abs,score)) if absolute else score
 if max(s)-sorted(s)[-2]<=1e-12:return None
 return s.index(max(s))
out=[]
for d in range(3):
 f=Path('../passage')/f'history{d}.txt'
 raw={}
 for l in f.read_text().splitlines():
  axis,a,b,k,*u=l.split()
  raw[int(a),int(b),int(k)]=list(map(D,u))
 assert len(raw)==156
 points=list(map(float,Path(str(f)+'.args').read_text().replace(chr(92)+'n','').split()[4:]))
 fixed=mask(*points[:2])
 def centered(a,b,i):
  q=[raw[a,b,k][i]-raw[a,9,0][i]-raw[9,b,k][i]+raw[9,9,0][i] for k in range(5)]
  return [float(v-sum(q)/5) for v in q]
 for t,j in enumerate([3,5,25,50,100,120]):
  p=points[2*t:2*t+2];moving=mask(*p)
  r=dict(axis=d,tick=j,distance=.2*dist(points[:2],p),shared=len(fixed&moving)/len(moving))
  ratios=[]
  for i,name in enumerate(['moving','fixed']):
   hits=[0,0];amps=[]
   for a in (-2,-1,1,2):
    for b in (-2,-1,1,2):
     x,y=[centered(c,b,2*t+i) for c in [a,0]]
     amps.append(length(x)/sqrt(5))
     for z in (0,1):hits[z]+=decode(x,y,z)==a*b%5
   r[name]=dict(signed=hits[0],absolute=hits[1],rms=amps)
  ratios=[x/y for x,y in zip(r['moving']['rms'],r['fixed']['rms'])]
  r['ratios']=[min(ratios),median(ratios),max(ratios),sum(x>1 for x in ratios)]
  print(d,j,round(r['shared'],3),*[r[n][k] for n in ['moving','fixed'] for k in ['signed','absolute']],*[round(x,3) for x in r['ratios']])
  out.append(r)
Path('results.json').write_text(json.dumps(out,indent=1))
