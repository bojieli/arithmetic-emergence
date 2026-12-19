import numpy as np
from pathlib import Path
a=np.load('../../round985/finewalk/walk.npz')
T=a['T'];v=a['v'];idx=a['ids']
H=float(1/np.mean(1/T));c=np.sqrt(H)
def intervals():
 checkpoints=np.where(v==0)[0][::4]
 b=np.array([1-j.bit_count()%2 for j in range(len(checkpoints))])
 g=np.flatnonzero((b[:-2]==0)&(b[1:-1]==1))+2
 assert checkpoints[g[0]]==1660
 small={}
 for i,j in zip(g,g[1:]):
  start,end=checkpoints[[i,j]]
  code=''.join(map(str,b[i-2:j]))
  visits=np.bincount(v[start:end])
  assert len(visits)==125 and np.ptp(visits)==0
  if code in small:
   l,r=small[code]
   assert np.array_equal(v[l:r],v[start:end])
  else:small[code]=start,end
 for code in sorted(small):
  yield code,*small[code]
 for n in [2,4,8,12]:
  yield f'seq{n}',*checkpoints[g[[0,n]]]
if __name__=='__main__':
 print(c,H,T.min(),T.max(),np.ptp(np.mean(1/T,0)))
 for k,l,r in intervals():print(k,l,r,r-l)
