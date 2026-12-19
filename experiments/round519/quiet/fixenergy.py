from pathlib import Path
import numpy as np
for file in Path('.').glob('p_*_0.5_*.npz'):
 d=dict(np.load(file))
 if d['E'][0]>20:
    d['E']=d['E']*.5
    np.savez_compressed(file,**d)
