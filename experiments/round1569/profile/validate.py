import numpy as np
for h in [2/3,.4,1/3]:
 r=h*np.arange(1,int(100/h))
 def S(t):
  t=t.clip(0,1)
  return t**3*(10-15*t+6*t*t)
 a=S((9-r)/9)
 b=S((r-11)/9)
 G=r*np.exp(-.5*(r*1.75/20)**2)
 shapes=np.stack([np.ones_like(r),1+a,1-a,1+b,1-b])
 assert np.all(shapes[:,round(10/h)-2:round(10/h)+1]==1)
 norms=(shapes**2)@(G**2)/(G@G)
 print(h,norms)
 assert min(abs(norms[3:]-1))>max(abs(norms[1:3]-1))
