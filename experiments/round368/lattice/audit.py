import numpy as np
from pathlib import Path
u=np.loadtxt('cpu.txt')
for k in ['canon64','canon','sim']:
 a=np.loadtxt('audit'+k+'.txt')[:,1:12]
 print(k,np.max(abs(u-a)),np.max(abs((a-u)/np.maximum(1,abs(u)))))
 assert np.max(abs((a-u)/np.maximum(1,abs(u))))<(1.e-11 if k=='canon64'else 1e-5)
