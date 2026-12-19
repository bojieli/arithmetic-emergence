from collections import Counter
from itertools import combinations_with_replacement
import numpy as np
def recover(values,N,r,missing):
 # stress check with bucketed exact-template equalities, not a noise rule
 counts=Counter(np.round(values,11))
 counts[1.]-=1
 assert counts[1.]>=0
 a=[x for x,m in counts.items() if m%2]
 p=(missing-len(a))//2
 assert 0<=p<=2
 h=np.r_[values,a]
 s=-sum(h)/2
 q=(N/r-h@h)/2
 if p==1:a.extend([s,s])
 if p==2:
  d=np.sqrt(max(0,2*q-s**2))
  a.extend([(s+d)/2]*2+[(s-d)/2]*2)
 return np.sort(a)
for n in [125,625]:
 for i,b in enumerate(np.load(f'bank{n}.npy')[0]):
  levels,ix,counts=np.unique(b[1:].round(11),return_inverse=True,return_counts=True)
  # Exhaustive at 125. At 625 sample random and force entire inverse pairs.
  rng=np.random.default_rng(n)
  def losses(m):
   if n==125:
    for group in combinations_with_replacement(range(len(levels)),m):
     hist=np.bincount(group,minlength=len(levels))
     if np.all(hist<=counts):yield hist
   else:
    for k in range(500):
     j=k%(m//2+1)
     row=np.repeat(np.arange(len(levels)),counts//2)
     hist=2*np.bincount(rng.choice(row,j,replace=False),minlength=len(levels))
     yield hist+np.bincount(rng.choice(np.repeat(np.arange(len(levels)),counts-hist),m-2*j,replace=False),minlength=len(levels))
  for m in range(1,6):
   err=t=0
   for hist in losses(m):
    y=recover(np.r_[1.,np.repeat(levels,counts-hist)],n,[10,16][i],m)
    err=max(err,max(abs(y-np.repeat(levels,hist))));t+=1
   print(n,i+1,m,t,err)
