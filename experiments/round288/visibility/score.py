from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import fsum
from collections import defaultdict
import json
# A Bloch eigenvector, with period five in X and alternating in Y.
def witnesses():
 a=[[0,0,0,-1,0]]*2+[[0,0,-1,1,-1]]*2+[[0,0,0,-1,0]]
 b=[[0,-1,0,1,1]]*2+[[0,1,0,0,0]]*2+[[0,-1,0,1,1]]
 pairs=set()
 for sep,v in [(1,a),(2,b)]:
  for o in range(5):
   h=lambda x,z:v[x%5][(z-o)%5]
   for x in range(5):
    assert h(x,o)==h(x,o+sep)==0
    for z in range(5):
     assert h(x-1,z)+h(x+1,z)-h(x,z+x)-h(x,z-x)==0
   pairs.add(tuple(sorted((o,(o+sep)%5))))
 assert len(pairs)==10
 for vis in combinations(range(5),3):
  for x in (1,2,3,4):
   for z in set(range(5))-set(vis):
    assert any((z+s*x)%5 in vis and (z+2*s*x)%5 in vis for s in (-1,1))
def certificate(d):
 # Enclose K0 from above and below. B is bounded with f_t < .1.
 K=F('0.208909')/d**2
 R=F('0.000005')/d**4
 Bs=6*K;Bf=6*(1+F('.208909'))
 g=F('.032');B=F('2.004')
 L=F('.04')*(g*((12*Bf+32*Bs)*R+(6*Bf+24*Bs)*R**3)+5*R**4/d**4)
 k=F('.04')*F('.208908')/d**2
 c=(B+2-k)/k
 G=(B+L)*(B+L+1)+1
 Q=G*(c+1)*L/k
 assert Q<1 and G<8
 return dict(radius=float(R),lip=float(L),c=float(c),G=float(G),Q=float(Q),gain=float(c*c/(1-Q)))
def score():
 rec=defaultdict(list);pairs=defaultdict(list)
 for line in Path('results.dat').read_text().splitlines():
  v=line.split()
  if v[0]=='pair':
   if v[2]=='0':assert float(v[4])==0
   else:pairs[v[1]].append(float(v[4]))
  else:rec['/'.join(v[1:5])].append(tuple(map(float,v[5:])))
 data={}
 assert len(rec)==30 and len(pairs)==2
 for tag,rows in rec.items():
  D,lev,nl,noise=map(float,tag.split('/'))
  assert len({row[0] for row in rows})==10
  peak=max(row[1] for row in rows)
  error=max(row[2] for row in rows)
  rms=max(row[3] for row in rows)
  assert peak<1
  if not lev and not noise:assert error<1.e-6
  if not lev and noise:assert error<certificate(int(D))['gain']*noise
  data[tag]=dict(peak=peak,error=error,rms=rms)
  if nl:print(tag,'peak',round(peak,4),'err',f'{error:.6g}','rms',f'{rms:.6g}')
 for j,z in pairs.items():print(j,[a/b for a,b in zip(z,z[1:])])
 bounds={d:certificate(d) for d in (1,2,4)}
 print(bounds)
 Path('summary.json').write_text(json.dumps(dict(rec=data,pairs=pairs,bounds=bounds),indent=1))
if __name__=='__main__':witnesses();score()
