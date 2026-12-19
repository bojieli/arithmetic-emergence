from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigvalsh
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round718/mixing'))
from cell import M
n=4; h=.1; s=1.1; B=.95
G=np.diff(np.eye(n+2),axis=0)[:,1:-1]/h
x=1+s*h*(np.arange(n+2)-(n+1)/2)
lam=eigvalsh(M)[1:]
print('profile',x)
print('mu2 min',lam[0])
for om in [32,128,512]:
 spectrum=np.concatenate([eigvalsh(np.block([
  [B*G.T@G+l*np.diag(x[1:-1]**2),om*s*np.sqrt(l)*G.T],
  [om*s*np.sqrt(l)*G,om**2*l*np.eye(n+1)]
 ])) for l in lam])
 print('Omega',om,'unstable',(spectrum<0).sum(),'minimum',spectrum.min())
 assert (spectrum<0).sum()==len(lam)*n
