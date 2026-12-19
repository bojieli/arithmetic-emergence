import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round727/flying')
from score import read,theory,x
from collections import defaultdict
amp=Path.cwd().name=='amplitude'
signals={};pred={}
for i in range(4):
 for s in Path(f'lane{i}.txt').read_text().splitlines():
  p=Path(f'data{i}')/('_'.join(s.split())+'.dat')
  if not p.exists():continue
  j,k,h,q,w,r,*y=map(float,s.split())
  a=y[0] if y else 1e-5
  z=np.fromfile(p,np.complex128).reshape(81,250)
  assert np.isfinite(z).all() and np.max(abs(z[0]-a*np.exp(-.5*(x/w)**2-1j*q*x)))<1.e-13
  signals[a,h,int(j),int(k),int(q>0)]=read(z*1e-5/a)
  pred[int(k),int(q>0)]=theory(k,q,w)
print('cases',len(signals))
table=defaultdict(list)
for a,h,j,k,l in sorted(signals):
 if l!=1:continue
 u=signals[a,h,j,k,l];b=signals[a,h,j,k,0]
 ref=pred[k,1];target=ref[1]/pred[k,0][1];ratio=u[1]/b[1]
 row=[ratio-target,u[0]-ref[0],min(b[-1],u[-1]),abs(u[4]-u[5]),ratio,u[0]]
 if amp:
  if (a,h,2,k,1) not in signals:continue
  row+=list((u-signals[a,h,2,k,1])[:2])+list((b-signals[a,h,2,k,0])[:2])
 table[a,h].append(row)
 print('case',a,h,j,k,*['%.8g'%z for z in row])
for (a,h),rows in sorted(table.items()):
 d=np.array(rows)
 if len(d)!=(4 if amp else 8):continue
 if amp:print('amp',a,h,'max tour ratio error, uniform mismatch, min power, max angular drift',abs(d[:2,0]).max(),abs(d[:2,6:]).max(),d[:,2].min(),d[:,3].max())
 else:print('disorder',h,'median ratio error, median differential error, max velocity error, min power',np.median(abs(d[:,0])),np.median(abs(np.diff(d[:,0].reshape(4,2),axis=1))),abs(d[:,1]).max(),d[:,2].min())
