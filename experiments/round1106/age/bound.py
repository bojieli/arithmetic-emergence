from age import phase,base
import numpy as np
from scipy.interpolate import PchipInterpolator
def bounds(ref,name):
 p,zero,_,_=phase(ref)
 q,v,_,_=phase(name)
 t=np.arange(len(p))
 x=PchipInterpolator(p,t)(q)
 xl=np.interp(q,p,t)
 tau=t*np.sqrt(1-v**2)
 print('calibration',name)
 for gap in [1000,3000]:
  best=None
  for i in range(2000,len(t)):
   if min(x[i],xl[i])<2000:continue
   j=max(np.searchsorted(tau,tau[i]+gap),np.searchsorted(x,x[i]+gap),np.searchsorted(xl,xl[i]+gap))
   if j>=len(t):break
   a=x[j:]-x[i];b=tau[j:]-tau[i]
   errors=abs(a-b)/(a+b)
   k=j+int(np.argmax(errors))
   row=(errors[k-j],i,k,x[i],x[k],b[k-j])
   if best is None or row>best:best=row
  err,i,j,ri,rj,b=best
  y=xl[j]-xl[i]
  # monotone rest phase alone brackets inverse duration within floor/ceil
  bottom=np.searchsorted(p,q[j])-1-np.searchsorted(p,q[i])
  top=bottom+2
  conservative=max(0,(bottom-b)/(bottom+b),(b-top)/(top+b)) if bottom>=gap and ri>=2001 else 0
  print(gap,i,j,'rest endpoints',ri,rj,'true moving',b,'ppm PCHIP linear bracket',err*1e6,abs(y-b)/(y+b)*1e6,conservative*1e6)
for ref,name in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('freer','freem')]:
 if all((base/(s+'.npz')).exists() for s in (ref,name)):bounds(ref,name)
