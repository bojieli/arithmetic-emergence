import numpy as np,csv
from pathlib import Path
for D in [260,300]:
 src=Path('../tide' if D==260 else '../far')
 root=Path('.' if D==260 else 'far')
 if not (root/'timing.csv').exists(): continue
 rows=list(csv.DictReader(open(root/'timing.csv')))
 y=np.array([float(a['calibrated']) for a in rows if a['name']=='mirror' and a['R']=='88'])
 for radius in (102,140,180):
    files=[src/f'{"full" if radius==102 else "wide"}_{radius}_{j}.npz' for j in range(5)]
    if not all(x.exists() for x in files):continue
    p=np.array([np.load(x)['net'][1] for x in files])
    print(D,radius,'mean SD measured, predicted, gap, centered RMS',*np.round([y.mean(),y.std(),p.mean(),p.std(),np.mean(y-p),np.std(y-p)],7))
