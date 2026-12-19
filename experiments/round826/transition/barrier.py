from test import B,np
from collections import defaultdict
counts=defaultdict(list)
for row in open('../../round819/relax/paths.txt').readlines()[1:]:
 f=row.split()
 if f[2:4]!=['6','0'] or int(f[4])>1 or int(f[5])!=100:continue
 path=np.frombuffer(bytes.fromhex(f[-1]),dtype='u1')
 a=B[path];flux=1/(1/a).mean(0)
 ratio=flux.max()/flux.min()
 costs=(B@((flux[None,:]/B)**2).T)/125
 ref=np.diag(costs).copy()
 np.fill_diagonal(costs,np.inf)
 mincost=(costs-ref[None,:]).min()
 counts[f[0],f[4]].append([ratio,mincost])
b=np.unique(B)
limit=min(b[1:]/b[:-1])
print('ratio bound',limit)
for key,rows in counts.items():
 r,m=np.array(rows).T
 print('group',key,len(r),'bound',sum(r<limit),'exact',sum(m>0),'range ratio',r.min(),r.max(),'min cost',m.min())
 assert (m[r<limit]>0).all()
for key,rows in counts.items():
 # Same norm for every possible row difference, conservatively use maximum.
 delta=B[:,None,:]-B[None,:,:]
 print('min relative perturbation (pointwise strain)',key,end=' ')
 bounds=[]
 for row in open('../../round819/relax/paths.txt').readlines()[1:]:
  f=row.split()
  if (f[0],f[4])!=key or f[2:4]!=['6','0'] or int(f[5])!=100:continue
  path=np.frombuffer(bytes.fromhex(f[-1]),dtype='u1')
  flux=1/(1/B[path]).mean(0)
  x=(flux[None,:]/B)**2
  pos=np.einsum('ijg,jg->ij',np.maximum(delta,0),x)
  neg=np.einsum('ijg,jg->ij',np.maximum(-delta,0),x)
  assert (pos>0).sum()==125*124
  inds=pos>0
  t=np.sqrt(neg[inds]/pos[inds]).max()
  bounds.append((1-t)/(1+t))
 print(min(bounds),np.median(bounds))
