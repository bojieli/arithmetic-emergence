import numpy as np
from pathlib import Path
d=np.loadtxt('buffer.txt',skiprows=1)
a=np.loadtxt('exact.txt',skiprows=1,max_rows=len(d))
assert (d[:,0]==a[:,0]).all() and d[-1,0]==5000
print('larger extension to 5000, E S Q A e50 e100 e150 mu',abs(a[:,2:-1]-d[:,2:-1]).max(0))
b=Path('../../round684/outgoing/pilot.txt')
if b.exists():
 u=np.loadtxt(b)
 s=np.loadtxt('local.txt',skiprows=1)
 s=s[s[:,1]==120]
 t,i,j=np.intersect1d(u[:,0],s[:,0],return_indices=True)
 print('R684 archive compared to R683 through',t[-1],'points',len(t),'E50 E100 E150 mu',np.max(abs(np.c_[u[i,5:8]*4*np.pi,u[i,11]]-s[j,6:10]),axis=0))
