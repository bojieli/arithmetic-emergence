import numpy as np,hashlib,csv
from pathlib import Path
files=[Path('../tide')/f'opposite_{i}.npz' for i in range(5)]
assert all(p.exists() for p in files)
with open('predictions.csv','x') as f:
 c=csv.writer(f);c.writerow(['file','sha256','R80','R88','R96'])
 for p in files:c.writerow([p,hashlib.sha256(p.read_bytes()).hexdigest(),*np.load(p)['net']])
