from run import *
from scipy.interpolate import PchipInterpolator
from scipy.integrate import cumulative_trapezoid
from scipy.special import erf
import csv
t=np.arange(8001)
def trace(s,h,dt,a,sigma):
 n=name(s,h,dt,a,sigma)
 path=Path('data/'+n+'.txt')
 if not path.exists():return
 z=np.loadtxt(path)
 if z.shape!=(8011,6):return
 assert np.all(z[:,0]==np.arange(len(z))) and np.isfinite(z).all()
 q=np.fft.fft(z[:,1:],axis=1)[:,cases[s][0]]/5
 phase=-np.unwrap(np.angle(q))
 return phase-phase[0],abs(q)/abs(q[0])
def worst(z):
 # convex test via prefix minima
 T=t[2000:]
 y=z[2000:]
 def gap(lam):
  out=[]
  for sign in [1,-1]:
   u=sign*y-lam*T
   j=np.argmax(u[1000:]-np.minimum.accumulate(u)[:-1000])+1000
   i=np.argmin(u[:j-999])
   out.append((u[j]-u[i],int(T[i]),int(T[j])))
  return max(out)
 l=0;r=.1
 for _ in range(43):
  mid=(l+r)/2
  if gap(mid)[0]>0:l=mid
  else:r=mid
 _,i,j=gap(l)
 return 1e6*(z[j]-z[i])/(j-i),i,j
def pulse(sigma,a):
 return cumulative_trapezoid(a*sigma*np.sqrt(np.pi/2)/20*(erf((t+10-3500)/(sigma*np.sqrt(2)))-erf((t-10-3500)/(sigma*np.sqrt(2)))),initial=0)
def calculate(s,h,dt,a,sigma):
 z=[trace(s,h,dt,b,sigma if b!=0 else 600) for b in [0,a,-a]]
 if any(x is None for x in z):return
 f=[x[0] for x in z];amp=min(min(x[1][2000:8001]) for x in z)
 inc=min(np.min(np.diff(x)) for x in f)
 if inc<=0:
  print('nonmonotone',s,h,dt,a,sigma,inc,amp)
  return
 E=np.loadtxt(name(s,h,dt,0,600)+'.energy')
 assert E.shape==(81,5)
 ratio=E[20:,2]/E[0,1];R=np.median(ratio)
 carrier=E[20:,4]/E[20:,3]
 inv=PchipInterpolator(f[0],np.arange(8011),extrapolate=False)
 plus=inv(f[1][:8001])-t;minus=inv(f[2][:8001])-t
 odd=(plus-minus)/2;even=(plus+minus)/2;theory=pulse(sigma,a)
 assert np.isfinite(odd).all()
 loc=int(bool(R>.5 and amp>.1))
 return odd,even,[s,h,dt,a,sigma,loc,amp,inc,(f[0][8000]-f[0][2000])/6000,E[0,1],R,min(ratio),np.median(ratio[-11:]),np.median(carrier),max(abs(E[:,1]/E[0,1]-1)),plus[-1],minus[-1],odd[-1],theory[-1],odd[-1]/theory[-1],*worst(odd-theory),worst(even)[0],worst(odd)[0]]
with open('scores.csv','w') as out:
 w=csv.writer(out)
 cols='s h dt a sigma loc minamp minphase restSlope E0 medianE100 minE100 lateE100 medCarrierIn100 worstEtot plus minus odd theory ratio errorPPM t1 t2 evenPPM peakPPM pairDiffPPM p1 p2 finalDiff'.split()
 w.writerow(cols)
 for s,h,dt,a,sigma in jobs:
  if a<=0:continue
  sample=calculate(s,h,dt,a,sigma)
  if sample is None:continue
  odd,even,row=sample
  ref=calculate('first',h,dt,a,sigma)
  if ref is not None:row.extend([*worst(odd-ref[0]),odd[-1]-ref[0][-1]])
  w.writerow(row)
  print(' '.join(str(x) if isinstance(x,(int,str)) else f'{x:.7g}' for x in row))
  np.savez_compressed('ages_'+name(s,h,dt,a,sigma)+'.npz',odd=odd,even=even)
