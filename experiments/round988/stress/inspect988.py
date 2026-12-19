import numpy as np,sys
from scipy.integrate import simpson
sys.path.insert(0,'../../round983/energy')
from sumrule import launchenergy
from pathlib import Path
for tag in ['weak','mixed','pure']:
 for path in sorted(Path('.').glob(tag+'*.npy')):
  a=np.load(path)
  en=launchenergy(tag,.2)
  print(path)
  for T in [1000,1200,1600]:
   i,e,s,m,d,b=simpson(np.concatenate([np.zeros((1,4,6)),a[:round(T/.4)]]),dx=.4,axis=0).T
   print(T,'I S M E-e E-B S+I-B',np.round(np.c_[i,s,m,en-e,en-b,s+i-b],7))
