from array import array
from math import sqrt,pi
from statistics import mean,pstdev
from pathlib import Path
import sys,json
out=[]
for N in map(int,sys.argv[1:] or [400,600]):
 d=array('d');L=2048*81
 with open(f'{N}.bin','rb') as f:
  d.fromfile(f,L*7);assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 g={}
 for l in Path(f'{N}.log').read_text().splitlines():
  if l.startswith('mean '):
   _,b,r,t,y=l.split()
   g.setdefault((int(b),int(r)),[]).append(float(y))
 assert [b for b,r in g]==[-1000,-100,-10,0,10,100,1000]
 for idx,((b,r),y) in enumerate(g.items()):
  curves=[]
  for n in range(0,2048,8):
   def sample(i):return mean(d[idx*L+81*j+i] for j in range(n,n+8))
   curves.append([(sample(5*a-1)-sample(5*a+1))/.4*4*pi*1.01*a*a for a in [8,10,12]])
  c=curves[-64:]
  worst=max(sqrt(mean((v-1)**2 for v in row)) for row in c)
  sd=list(map(pstdev,zip(*c)))
  av=list(map(mean,zip(*c)))
  print(N,b,r,'%.4g'%worst,[round(x,4) for x in av],max(sd),y[-1])
  out.append(dict(N=N,ppm=b,ramp=r,worst=worst,sd=sd,av=av,curve=curves,mean=y))
Path('results.json').write_text(json.dumps(out,indent=1))
