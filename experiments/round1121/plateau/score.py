from run import *
from scipy.interpolate import PchipInterpolator
from scipy.integrate import cumulative_trapezoid
from scipy.special import ndtr
import csv
def worst(t,y):
 def gap(lam):
  out=[]
  for sign in [1,-1]:
   u=sign*y-lam*t
   j=np.argmax(u[1000:]-np.minimum.accumulate(u)[:-1000])+1000
   i=np.argmin(u[:j-999])
   out.append((u[j]-u[i],i,j))
  return max(out)
 l=0;r=.1
 for _ in range(43):
  mid=(l+r)/2
  if gap(mid)[0]>0:l=mid
  else:r=mid
 _,i,j=gap(l)
 return 1e6*(y[j]-y[i])/(j-i),int(t[i]),int(t[j])
def pulse(t,a,sig):
 def F(x):
  z=(x-2200)/sig
  return a*((x-2200)*ndtr(z)+sig*np.exp(-z*z/2)/np.sqrt(2*np.pi))
 return (F(t+10)-F(t-10))/20
def rate(y):return 1e6*(y[-1]-y[0])/(len(y)-1)
def trace(p):
 z=np.fromfile(p+'.bin',np.complex128)
 phase=-np.unwrap(np.angle(z))
 return phase-phase[0],abs(z)/abs(z[0]),np.loadtxt(p+'.energy')
def write(name,cols,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f)
  w.writerow(cols.split())
  w.writerows(rows)
def calc(t,params=jobs,file=label,step=10,prefix=''):
 rows=[];contrasts=[];blanks=[];diag=[];seen=set()
 for x,h,d,a,sig in params:
  if a<=0:continue
  if x=='blank':
   z=np.fromfile(file(x,h,d,a,sig)+'.bin',np.complex128)
   assert len(z)>t[-1]*step
   err=z.real-pulse(np.arange(len(z))/step,a,sig)
   blanks.append([h,d,sig,max(abs(err))*1e6,max(abs(err[t*step]))*1e6])
   continue
  if (h,d,a,sig) in seen:continue
  seen.add((h,d,a,sig))
  p=[h,d,a,sig]
  theory=cumulative_trapezoid(pulse(t,a,sig),initial=0)
  odd={};even={};sparse={}
  for y in 'fsm':
   z=[trace(file(y,h,d,b,sig if b else 0)) for b in [0,a,-a]]
   f=[q[0] for q in z]
   for b,(q,amp,E) in zip([0,a,-a],z):
    idx=(E[:,0]>=t[0])&(E[:,0]<=t[-1])
    ei=E[idx,2]/E[0,1]
    qi=E[idx,4]/E[idx,3]
    assert np.min(np.diff(q))>0 and len(q)>t[-1]*step
    diag.append([y,h,d,b,sig,min(amp[t[0]*step:t[-1]*step+1]),min(np.diff(q))*step,E[0,1],np.median(ei),min(ei),np.median(qi),min(qi),max(abs(E[:,1]/E[0,1]-1))])
   def ages(stride):
    inv=PchipInterpolator(f[0][::stride],np.arange(len(f[0]))[::stride]/step,extrapolate=False)
    v=inv(np.array(f[1:])[:,t*step])-t
    assert np.isfinite(v).all()
    return (v[0]-v[1])/2,(v[0]+v[1])/2
   odd[y],even[y]=ages(1)
   sparse[y]=ages(step)[0]
   rows.append([y,*p,rate(odd[y]),rate(theory),*worst(t,odd[y]-theory),rate(even[y]),worst(t,even[y])[0],worst(t,odd[y]-sparse[y])[0]])
  for u,v in ('sf','mf','sm'):
   z=odd[u]-odd[v];w=even[u]-even[v]
   contrasts.append([u+v,*p,rate(z),*worst(t,z),worst(t,z+w)[0],worst(t,w-z)[0],worst(t,w)[0],worst(t,z-sparse[u]+sparse[v])[0]])
 write(prefix+'rates','case h dt a sig rate target worst t1 t2 evenRate evenPeak cadence',rows)
 write(prefix+'pairs','pair h dt a sig diff peak t1 t2 plus minus even cadence',contrasts)
 write(prefix+'blank','h dt sig all late',blanks)
 write(prefix+'local','case h dt signed sig minamp minPhase E0 medE minE medQ minQ totalEerr',diag)
 for row in rows+contrasts:
  print(' '.join(str(x) if isinstance(x,(int,str)) else f'{x:.7g}' for x in row))
if __name__=='__main__':calc(np.arange(5000,8001))
