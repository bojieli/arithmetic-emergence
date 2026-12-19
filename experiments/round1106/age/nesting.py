from age import phase,base
import numpy as np
# The longer true interval is strictly inside the shorter one in phase.
# Outer uses floor on left and ceil on right. No interpolation.
def bound(p,q,dt1,dt2,gap):
 a=np.searchsorted(p,q,side='right')-1
 b=np.searchsorted(p,q)
 best=(-1,)
 for i in range(2000,len(q)):
  if a[i]<2000:continue
  j=max(int(i+np.ceil(gap/dt2)),int(np.searchsorted(b,a[i]+np.ceil(gap/dt1))))
  end=np.searchsorted(b,len(p))
  if j>=end:break
  inner=(np.arange(j,end)-i)*dt2
  outer=(b[j:end]-a[i])*dt1
  ratio=(inner-outer)/(inner+outer)
  k=np.argmax(ratio)
  row=(float(1e6*ratio[k]),int(a[i]),int(b[j+k]),i,int(j+k),float(outer[k]),float(inner[k]),float(q[i]-p[a[i]]),float(p[b[j+k]]-q[j+k]))
  if row>best:best=row
 return best
for ref,name in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('freer','freem')]:
 if all((base/(s+'.npz')).exists() for s in (ref,name)):
  p,_,_,_=phase(ref);q,v,_,_=phase(name)
  dt=np.sqrt(1-v**2)
  for gap in (1000,3000):
   A=bound(p,q,1,dt,gap);B=bound(q,p,dt,1,gap)
   print('nested',name,gap,'outer rest' if A>=B else 'outer moving',max(A,B),flush=True)
