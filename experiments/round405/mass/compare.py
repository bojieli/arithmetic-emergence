import numpy as np
from pathlib import Path
def read(path):
 out={}
 for line in Path(path).read_text().splitlines()[1:]:
  f,*rest=line.split()
  if not f.endswith('_.1.dat'):continue
  out[f,*rest[:3]]=np.array(rest[3:],float)
 return out
a=read("aligned.txt");b=read("half/half.txt")
assert len(b)==54 and len(a)==108
print('half step count',len(b))
d=np.stack([b[k]-a[k] for k in b])
print('max shifts in E0, charge, loss, predicted error, remnant error, budget, fluxes',abs(d).max(0))
print('max half step static estimate errors',abs(np.stack([b[k] for k in b if k[2:]==('320','640')])[:,3]).max())
x=np.loadtxt('half/half.txt',skiprows=1,usecols=(1,2,3,4,5,6,7,8,9,10,11,12,13))
print('flux',abs(x[:,-2]).max())
