import sys
import numpy as np
from collections import Counter
from pathlib import Path
sys.path.insert(0,'../../round718/mixing')
from cell import b
q=np.rint(b*400).astype(int)
g=int(sys.argv[1])
rows=[np.array(line.split(),int)[2:] for line in Path(sys.argv[2]).read_text().splitlines()]
for model in [g,-1]:
 # Independent simulator. Explicit translations of all labels, with independent coordinate arrays.
 labels=np.arange(125)
 if model==0:
  A=((labels//5+1)%25)*5+labels%5
  B=(labels//5)*5+(labels%5+1)%5
 else:
  A=(labels+(1 if model==2 else 5))%125
  B=(labels+(2 if model==2 else 10))%125
 assert np.all(A[B]==B[A])
 p=labels.copy()
 seen=Counter()
 starts=[[],[]]
 out=[]
 for j in range(32000):
  i=p[0]
  if i==0 and seen[i] and seen[i]%4==0:
   starts[1-bin(seen[i]//4-1).count('1')%2].append(j)
  out.append(q[p])
  p=(A if bin(seen[i]).count('1')%2 else B)[p]
  seen[i]+=1
 out=np.array(out)
 if model<0:
  assert len(seen)==25
  speed=np.mean(400/q[(labels[:,None]+np.arange(0,125,5))%125],axis=1)**-.5
  print('disconnected control',len(seen),np.unique(speed))
  assert np.ptp(speed)>.01
  continue
 assert len(seen)==125
 for a,c in enumerate(starts):
  count=Counter()
  cuts=np.loadtxt(f'g{g}-cuts{a}',max_rows=125,dtype=float)[:,1].astype(int)
  for u,v in zip(c[1:],c[2:]):
   n=v-u
   count[n]+=1
   for j,k in enumerate(cuts):
    assert np.array_equal(out[u-k:v-k,j],rows[375*a+j*3+n//500-1])
  assert len(count)==3
  print('model',g,'checkpoint',a,'observed intervals',count,'cut range',min(cuts),max(cuts))
print('speed',np.mean(400/q)**-.5)
