import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
l,V=np.linalg.eigh(M);Q=V[:,[1,np.argmin(abs(l-.81765**2)),124]]
for j in range(3):
 p=open(f'../../round721/tour/0_{j}.bin','rb').read()
 with open(str(j)+'.bin','wb') as f:
  f.write(p[:2504]);(np.sqrt(125)*1e-5*Q.T).tofile(f);f.write(p[3504:])
np.savetxt('mass.txt',np.sqrt(np.diag(Q.T@M@Q)))
