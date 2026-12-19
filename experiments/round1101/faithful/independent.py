import numpy as np
from itertools import product
from pathlib import Path
pairs=np.array(list(product([1,-1],repeat=2)))
ref=.009208151015845567**2*np.exp(-1/49)
def measure(folder):
 a=np.array([np.loadtxt(Path(folder)/f'{i}_{j}_2.txt') for i,j in pairs])
 assert a.shape==(4,401,8) and np.all(a[:,:,0]==np.arange(401)*100) and np.isfinite(a).all()
 x=a[:,300:,6:]/ref
 z=x*pairs[:,None,:]
 print(folder,'min joint-channel margins',z.min((0,1)),'correct words',np.sum(np.all(z>.1,axis=2),axis=1),'all four',sum(np.min(z,axis=(0,2))>.1),'opposites',np.sum(z<-.1))
 for k in range(2):
  plus=pairs[:,k]==1
  minus=np.where(~plus)[0]
  assert np.all(pairs[plus,1-k]==pairs[minus,1-k])
  v=x[plus,:,k];w=x[minus,:,k]
  r=z[plus,:,1-k];s=z[minus,:,1-k]
  print('flip',k,'response successes',sum(((v>.1)&(w<-.1)).ravel()),'other bit both correct',sum(((r>.1)&(s>.1)).ravel()),'median change in other signal absolute and fractional',np.median(abs(r-s)),np.median(2*abs(r-s)/(abs(r)+abs(s))))
 print('word: medJ[0,1] E100 median min E energy change')
 for k,p in enumerate(pairs):
  E=a[k,300:,5]/a[k,0,4]
  print(p,z[k].mean(0),np.median(z[k],axis=0),np.median(E),min(E),max(np.diff(a[k,:,4]))/a[k,0,4])
 return np.median(z,1)
print('change between resolutions',measure('half')-measure('.'))
