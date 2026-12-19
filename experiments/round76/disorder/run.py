from array import array
from statistics import mean
from math import sqrt,pi
from pathlib import Path
import json,sys
def rms(y):return sqrt(mean(x*x for x in y))
out=[];m=401;L=320*3*m
for base in [1,3]:
 d=array('d')
 with open(str(base)+'.bin','rb') as f:
  d.fromfile(f,18*L)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 for q in range(6):
  B=q*3*L
  vals=[[],[],[],[]]
  for j in (1,2,3):
   step=.2*sqrt(j)
   for i in range(1,200):
    r=i*step
    if not 8-1e-9<=r<=24+1e-9:continue
    def v(k,a):
     start=B+k*L+(280*3+j-1)*m+i+a
     return mean(d[t] for t in range(start,start+120*m,3*m))
    def obs(a):
     x,y,z=[v(k,a) for k in range(3)]
     return [(x-y)/2,x,z,x-z]
    for h,(a,b,c) in enumerate(zip(obs(-1),obs(0),obs(1))):
     f=4*pi*1.01*r
     vals[h].append((b*f-(h!=2),(a-c)/(2*step)*r*f-(h!=2)))
  res=[list(map(rms,zip(*v))) for v in vals]
  out.append(dict(seed=base+q%2,eps=10**(q//2-5),paired=res[0],single=res[1],noise=res[2],subtracted=res[3]))
  print(base+q%2,q//2,*['%.4g'%x for v in res[:3] for x in v])
Path('results.json').write_text(json.dumps(out,indent=1))
