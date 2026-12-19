from pathlib import Path
import numpy as np
for f in sorted(Path('../../round636/step').glob('*.dat')):
 t,w,y=np.loadtxt(f).T;i=(t>=5e4)&(t<5.5e5)
 z=np.polyfit(t[i],np.log(y[i]),1)
 print(f,'measured',z[0],'intercept',np.exp(z[1]),'R2',1-np.var(np.log(y[i])-z[0]*t[i])/np.var(np.log(y[i])))
