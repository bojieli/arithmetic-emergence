from array import array
from pathlib import Path
from math import sqrt,tau
from cmath import phase
from statistics import median
import sys,json
out=[]
L=22*61*3
for law in map(int,sys.argv[1:] or range(5)):
 d=array('d')
 with open(f'{law}.bin','rb') as f:
  d.fromfile(f,108*L)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 flags=[list(map(int,x.split()[1:])) for x in Path(f'{law}.log').read_text().splitlines() if x.startswith('run ')]
 assert len(flags)==108
 for i,p in enumerate((0,-1000,1000)):
  vals=[]
  for a in range(-1,5):
   for b in range(-1,5):
    case=36*i+6*(a+1)+b+1
    assert flags[case]==[law,p,a,b,0]
    off=case*L+21*183
    z=sum(complex(d[k],d[k+1])**2 for k in range(off,off+183,3))/61
    vals.append(dict(a=a,b=b,amp=sqrt(abs(z)),prediction=3*round(phase(z)*5/tau)%5))
  cases=[v for v in vals if min(v['a'],v['b'])>=0]
  ctrl=[v for v in vals if min(v['a'],v['b'])<0]
  scores=[]
  for cutoff in (1e-9,2e-10,1e-12):
   hit=sum(v['amp']>cutoff and v['prediction']==v['a']*v['b']%5 for v in cases)
   abstain=sum(v['amp']<=cutoff for v in cases)
   false=sum(v['amp']>cutoff for v in ctrl)
   scores.append([hit,abstain,false])
  a=[v['amp'] for v in cases]
  c=max(v['amp'] for v in ctrl)
  print(law,p,scores,min(a),median(a),max(a),c)
  out.append(dict(law=law,ppm=p,scores=scores,minimum=min(a),median=median(a),maximum=max(a),control=c,readings=vals))
Path('results.json').write_text(json.dumps(out,indent=1))
