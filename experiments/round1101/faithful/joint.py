from pathlib import Path
import numpy as np
from itertools import product
ref=.009208151015845567**2*np.exp(-1/49)
for folder in ['.','half']:
 tests=[]
 for i,j in product([1,-1],repeat=2):
  for mode in ([2,1] if i==1 and folder=='.' else [2]):
   path=Path(folder)/f'{i}_{j}_{mode}.txt'
   if not path.exists() or path.read_bytes().count(b'\n')!=401:continue
   a=np.loadtxt(path)
   assert a.shape==(401,8) and np.all(a[:,0]==np.arange(401)*100)
   y=a[-101:]
   p=abs(y[:,1])/y[:,2]-.5
   m=y[:,7]/ref
   s=i*j*p
   z=j*m
   valid=(y[:,2]/ref>.1)&(abs(m)>.1)&(p!=0)
   ok=valid&(z>0)&(s>0)
   print(folder,i,j,mode,'ok erased wrong',sum(ok),sum(~valid),sum(valid&~ok),'min parity margin, sign margin, Q/ref',min(s),min(z)-.1,min(y[:,2])/ref)
   if mode==2: tests.append(ok)
 if len(tests)==4:print('all words simultaneously',sum(np.all(tests,axis=0)))
