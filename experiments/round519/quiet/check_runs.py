from pathlib import Path
import numpy as np,glob,csv
files=[f for f in Path().glob('*.npz') if len(f.name.split('_'))==8]
for f in files:
 z=np.load(f)
 assert all(np.isfinite(z[k]).all() for k in z.files),f
 assert (np.diff(z['t'])==.5).all() and z['t'][-1]==int(f.stem.split('_')[-1]),f
 assert np.max(abs(np.diff(np.unwrap(np.angle(z['Worigin'])))))<.5,f
 assert min(z['mom'][:,6])>0
print('Axial records',len(files),'finite and continuous phase checks passed')
for f in ['grid.csv','C.csv','forecast.csv','validation.csv','single.csv','score.csv']:
 rows=list(csv.DictReader(open(f)))
 print(f,len(rows),'rows')
for r in csv.DictReader(open('validation.csv')):
 if r['style']=='quad':
    print(r['w'],r['key'],*(round(float(r[k]),6) for k in ['endpoint','average','maxerr','returnErr','speed','sep','peak']))
