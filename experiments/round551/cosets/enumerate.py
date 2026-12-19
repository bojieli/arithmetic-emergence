# Coordinates x,y,w,t, t=z-xy/2 in F5.
import numpy as np,itertools,collections,csv
from math import prod
p=5
A=np.indices((5,)*4).reshape(4,-1).T
def enc(u):return (u%5)@np.array([125,25,5,1])
def mul(u,v):
 w=u+v
 w[...,3]+=3*(u[...,0]*v[...,1]-v[...,0]*u[...,1])
 return w%5
def spaces():
 for k in range(5):
  for piv in itertools.combinations(range(4),k):
   pairs=[(i,j) for i in range(k) for j in range(piv[i]+1,4) if j not in piv]
   for vals in itertools.product(range(5),repeat=len(pairs)):
    B=np.eye(4,dtype=int)[list(piv)]
    for ij,v in zip(pairs,vals):B[ij]=v
    vec=np.array(list(itertools.product(range(5),repeat=k)))@B%5
    if 1 not in enc(vec) and k>1 and np.any((B[:,0,None]*B[:,1]-B[:,1,None]*B[:,0])%5):continue
    yield B,vec
G=np.vstack((np.eye(4,dtype=int)[:3],-np.eye(4,dtype=int)[:3]))
out=[]
for B,V in spaces():
 H=enc(V)
 # right multiplication by every generator from points in H must have same coset counts
 pts=mul(V[:,None,:],G)
 def labels(x):return enc(mul(x[...,None,:],V)).min(-1)
 q=np.sort(labels(pts),axis=1)
 equitable=np.all(q==q[0])
 normal=(1 in H or not np.any(B[:,:2]))
 live=1 not in H
 out.append((len(H),625//len(H),int(normal),int(equitable),int(live),' '.join(map(str,enc(B)))))
with open('table.csv','w') as f:
 w=csv.writer(f);w.writerow('size fields normal equitable live basis'.split());w.writerows(out)
print(len(out))
for key,n in sorted(collections.Counter(t[:5] for t in out).items()):print(key,n)
print('survivors',[x for x in out if x[3] and x[4]])
