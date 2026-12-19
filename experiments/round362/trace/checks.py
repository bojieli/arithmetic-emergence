from itertools import product
from collections import defaultdict
from math import factorial
import numpy as np
arr=np.load('scan.npy')
fs=[(0,)+t for t in product(range(5),repeat=4)]
target=fs.index(tuple(range(5)))
for region in [[0],[1],[0,1],[2],[3],[2,3],[2,3,4]]:
 for full in [0,1]:
  M=[]
  for idx in region:
   c=[0,0,1,0,4][idx]
   vals=arr[:,:,idx,:]
   M.append(np.max(abs(vals+vals[:,:,(2*c-np.arange(5))%5]),axis=-1)/2 if full else abs(vals[:,:,c]))
  m=np.max(M,axis=0)
  for n in [1,4]:
   e=m[:,:n].max(axis=1); other=np.delete(e,target)
   print(region,full,n,e[target],other.min(),[int(sum(other<=2*tol))for tol in [1e-9,1e-12,1e-15]],fs[np.argsort(e)[1]])
L=240;t=4
bound=2*np.sqrt(2)*(t*np.sqrt(13.44))**72/factorial(72)
print('image bound t4 L240',bound)
# exact leading coefficients from 2D propagation. W is a scalar factor independent of counter.
links=[(h*j,w)for j,w in [(-4,3),(1,24),(6,-2),(5,1)]for h in [1,-1]]
def run(f):
 data={(0,0,0):1,(0,0,1):-1}
 for step in range(1,7):
  out=defaultdict(int)
  for (x,y,z),v in data.items():
   for l,w in links:
    for i,j,k in [(x+l,y,z),(x,y+l,(z+l*f[x%5])%5)]:
     if abs(abs(i)-1)+abs(j-1)<=6*(6-step):
      out[i,j,k]+=w*v
  data=out
  yield [(data.get((x,1,c),0),max(abs(data.get((x,1,t),0)+data.get((x,1,(2*c-t)%5),0)) for t in range(5)))for x,c in [(1,1),(-1,0)]]
h=np.array([list(run(f))for f in fs])
for n in range(2,7):
 for t in [0,1]:
  ok=np.all(h[:,:n,:,t]==0,axis=(1,2))
  print('exact powers',n,'full',t,'survive',sum(ok),[fs[i] for i in np.where(ok)[0][:4]])
