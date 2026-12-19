from audit import fetch,roots,np
from pathlib import Path
import json
f,arr=fetch(next(roots[0].glob('results/1692/*/*4405.out')))
t,y,_=arr[0,2].T
e=y-t
control=arr[0,0,:,1]-arr[0,0,:,0]
best=0
for sign in [-1,1]:
 for _ in range(32):
  u=e*sign*1e6-best*t
  z=u[1200:]-np.minimum.accumulate(u[:-1200])
  if z.max()<1e-5:break
  j=int(z.argmax())+1200
  i=int(u[:j-1199].argmin())
  best=sign*(e[j]-e[i])*1e6/(t[j]-t[i])
  witness=i,j
i,j=witness
assert abs(best-500.81956944)<1e-5
print(1204+i/2,1204+j/2)
for v in [e,control,e-control]:print((v[j]-v[i])*1e6/(t[j]-t[i]))
