from age import phase,base
from scipy.interpolate import PchipInterpolator
import numpy as np
def search(ref,name):
 p,_,_,_=phase(ref)
 q,v,_,_=phase(name)
 t=np.arange(len(p))
 age=PchipInterpolator(p,t,extrapolate=False)(q)
 u=t*np.sqrt(1-v**2)
 margin=1e6
 for minimum in [100,500,1000,3000]:
  # extreme running intercepts of age-(1±error)*tau test all intervals
  # search exact maximum by enumeration
  step=int(np.ceil(minimum/np.sqrt(1-v*v)))
  best=(-1.,)
  for i in range(2000,len(t)-step):
   sl=slice(i+step,None)
   error=1e6*((age[sl]-age[i])/(u[sl]-u[i])-1)
   j=abs(error).argmax()
   best=max(best,(abs(float(error[j])),i,i+step+int(j),float(error[j])))
  print(name,minimum,*best)
if __name__=='__main__':
 for ref,name in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('freer','freem')]:
  if all((base/(s+'.npz')).exists() for s in (ref,name)):search(ref,name)
