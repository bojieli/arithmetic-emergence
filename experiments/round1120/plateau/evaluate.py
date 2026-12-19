import numpy as np
from scipy.special import ndtr
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import PchipInterpolator
from pathlib import Path
import sys
sys.path.insert(0,'../../round1118/pulse')
from score import read
t=np.arange(8001)
def incident(s):
 def F(r):
  z=(r-2200)/s
  return .001*s*(z*ndtr(z)+np.exp(-z*z/2)/np.sqrt(2*np.pi))
 return (F(t+10)-F(t-10))/20
def worst(e):
 ans=(-1.,)
 for i in range(5000,7001):
  a=1e6*(e[i+1000:]-e[i])/np.arange(1000,8001-i)
  k=abs(a).argmax()
  ans=max(ans,(float(abs(a[k])),float(a[k]),i,int(i+1000+k)))
 return ans[1:]
def run(c,w,s):
 root=c+'_'+str(w)
 phase,*_=read('../../round1118/pulse/'+root+'.ref')
 inv=PchipInterpolator(phase,np.arange(len(phase)),extrapolate=False)
 A=[];amps=[]
 for sign in ['','-']:
  q,_,_,r=read(root+'_'+str(s)+'_'+sign+'.001.dat')
  A.append(inv(q)-t);amps.append(min(r[5000:]))
 assert np.isfinite(A).all()
 return (A[0]-A[1])/2,(A[0]+A[1])/2,min(amps)
def rate(y):return 1e6*(y[-1]-y[5000])/3000
if __name__=='__main__':
 for c in ['1_.1','.5_.05']:
  for s in [200,600]:
   b=incident(s)
   exact=cumulative_trapezoid(b,initial=0)
   blank=np.loadtxt('blank_'+c.split('_')[0]+'_'+str(s)+'.dat')[:,1:]
   assert np.all(blank==blank[:,0:1])
   print(c,s,'vacuum max ppm',max(abs(b-blank[:,0]))*1e6,'predicted late',rate(exact))
   series=[]
   for w in (60,70,80):
    d,e,a=run(c,w,s);series.append(d)
    print(w,'rate',rate(d),'residual',*worst(d-exact),'even',worst(e)[0],'min amp',a)
   print('spread',np.ptp([rate(y) for y in series]),'max diff',max(abs(worst(x-y)[0]) for i,x in enumerate(series) for y in series[:i]))
