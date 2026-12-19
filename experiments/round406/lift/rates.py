import numpy as np,glob
for f in sorted(glob.glob('seed*bin.dat')):
 t,y=np.loadtxt(f).T
 assert len(y)==201
 print(f,*[np.polyfit(t[a:b],np.log(y[a:b]),1)[0] for a,b in [(40,181),(40,111),(110,181)]],y[-1]/y[0])
