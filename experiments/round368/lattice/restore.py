import numpy as np,sys,hashlib
from pathlib import Path
for p in Path('.').glob('points*.npz'):
 with np.load(p,allow_pickle=False) as f:
  for key in f.files:
   if sys.argv[1:] and key not in sys.argv[1:]:continue
   f[key].astype('d').tofile(key+'.bin')
