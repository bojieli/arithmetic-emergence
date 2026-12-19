import numpy as np,glob
for name in sorted(glob.glob('late*.bin.dat')):
 a=np.loadtxt(name)
 assert a.shape==(1001,5) and np.isfinite(a).all()
 t,E,N,V,C=a.T
 print(name,*['%.8g'%x for x in [E[0],min(E),E[-201:].mean(),N[0],N[-201:].mean(),max(V/C),np.mean((V/C)[-201:]),C[-201:].mean()]])
