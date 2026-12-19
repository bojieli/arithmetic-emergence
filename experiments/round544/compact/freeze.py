from pathlib import Path
import numpy as np,hashlib,csv
from empirical import keys
files=[Path('..')/'tide'/f'amp_{a}_{cut}_{j}.npz' for a in keys.values() for cut in [102,140] for j in range(5)]
files.extend(Path(k+'.npz') for k in keys)
files.append(Path('../tide/baseline.npz'))
assert all(p.exists() for p in files)
with open('predictions.csv','x') as fp:
 c=csv.writer(fp);c.writerow(['file','sha256','R80','R88','R96'])
 for p in files:
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    a=np.load(p)
    vals=a['net'] if p.stem!='baseline' else a['baseline']
    if vals.ndim>1:vals=vals.mean(axis=0)
    c.writerow([p,h,*vals])
