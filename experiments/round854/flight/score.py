from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round841/models')
from model import measurement,U
f=Path('balanced_.48_.02_0_480.txt')
ref=Path('../../round851/energy/balanced_.48_.02_0_240.txt')
rest=Path('../../round832/flight/balanced_0_.02_0_480.txt')
def logs(f,k):
 return np.array([s.split()[1:] for s in open(f.with_suffix('.log')) if s.startswith(k)],float)
if f.exists() and ref.exists():
 a=np.loadtxt(f)
 dx=abs(a[:241,1]-np.loadtxt(ref)[:,1]).max()
 e=logs(f,'energy')[:,1:].reshape(9,3,4)
 p=logs(ref,'energy')[:,1:].reshape(5,3,4)
 delta=np.max(abs(e[:5,1,:2]/p[:,1,:2]-1))
 print('prefix',dx,delta,'pass',dx<1e-5 and delta<.001)
 E=e.sum(2);E/=E[0].copy()
 q=logs(f,'moment')
 print('t global R40 R65 power40',np.c_[q[:,0],E,q[:,3]/q[0,3]])
 print('energy pass',np.min(E[:,1])>=.90 and np.max(abs(E[:,0]-1))<.005)
 if rest.exists():
  for lo in [40,160,280]:
   for method in ['causal','hilbert']:
    v,r,_=measurement(f,rest,lo,lo+160,method)
    err=r-np.sqrt(1-(v/U)**2)
    print(lo,method,v,r,err,'pass',abs(err)<.003)
