from pathlib import Path
from glob import glob
import numpy as np
from scipy.interpolate import PchipInterpolator
br=Path('branch.txt').read_text().splitlines()
B=np.array([[float(a.split()[5]),float(b.split()[3])] for a,b in zip(br[::2],br[1::2])])
# solver amp R tol w m status
B[:,0]=[float(a.split()[4]) for a in br[::2]]
predict=PchipInterpolator(B[:,1],B[:,0],extrapolate=False)
for name in sorted(glob('c*.dat')):
 a=np.loadtxt(name)
 assert a.shape==(3201,8) and np.isfinite(a).all()
 e40,q40,t,e,q,leak,cr,ci=a.T
 phi=np.unwrap(np.angle(cr+1j*ci))
 def avg(x,j=3):return np.mean(x[j*800:j*800+801])
 z=slice(2400,None)
 omega=np.polyfit(t[z],phi[z],1)[0]
 w=predict(avg(q))
 print(name,*['%.8g'%x for x in (avg(e,2)/e[0],avg(e)/e[0],avg(e40)/e[0],avg(q),omega,w,omega/w-1,max(leak),np.std(np.diff(phi[z])),(e[2400]-e[-1])/e[0])])
