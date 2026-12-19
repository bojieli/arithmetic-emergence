import numpy as np
from pathlib import Path
for j in range(3):
 for h in ('.1','.05'):
  rows=[]
  for d in (100,180,280):
   p=Path(f'{j}_{d}_{h}.txt')
   if not p.exists() or not p.stat().st_size:continue
   a=np.loadtxt(p);t=a[:,0];L=a[:,1::2];R=a[:,2::2]
   assert len(a)==10*d+201 and np.isfinite(a).all()
   z=L-R;u=(L+R)/2
   i=(t>=d-40)&(t<d-10)
   late=t>=d-6
   y=L[:,:3]-R[:,:3]*L[0,:3]/R[0,:3]
   v=np.zeros_like(y)
   for k in range(3):
    X=np.array([u[:,k],np.roll(u[:,k],1)]).T
    # Estimate the local slow oscillation's odd to even transfer, allowing gradual drift.
    tau=(t-d+25)/15
    X=np.hstack([X*tau[:,None]**r for r in range(3)])
    v[:,k]=z[:,k]-X@np.linalg.lstsq(X[i],z[i,k],rcond=None)[0]
   for name,b in (('raw',z),('normalized',y),('drift',v)):
    r=np.max(abs(b[late]),0)
    e=abs(b[i,0]).max()
    print(j,h,d,name,'train %.3g signal %.3g null %.3g S/N %.3g'%(e,r[0],r[2],r[0]/max(e,r[2])))
    if name=='drift':rows.append((min(r[:2]),max(e,r[2])))
  if len(rows)==3:print('common',j,h,min(x for x,y in rows),max(y for x,y in rows))
