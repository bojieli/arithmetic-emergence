import csv
from pathlib import Path
import numpy as np
from collections import defaultdict
rows=defaultdict(list)
for p in csv.DictReader(open('../freefall/scores.csv')):
    if [p[k] for k in ('h','dt','N','step')]!=['2','0.05','64','1']:continue
    key=(p['source'],p['D'],p['R'])
    rows[key].append([float(p[k]) for k in ['matched','even','odd','field','K']])
errors=[]
for (tag,D,R),data in sorted(rows.items()):
    name=Path(f'axis_{tag}_{D}_9_2_0.05.npz')
    if not name.exists():continue
    z=np.load(name)
    idx=['100','108','112'].index(R)
    obs,even,odd,field,kin=np.mean(data,0)
    pred=z['net'][idx]
    diff=np.array([even,odd,pred])-obs
    if R=='108':
        print('tag D obs even odd inertial errors',tag,D,obs,even,odd,pred,diff)
        errors.append(diff)
if errors:
    print('N RMS MAX',len(errors),np.sqrt(np.mean(np.array(errors)**2,axis=0)),np.max(np.abs(errors),axis=0))
def norm(x):return np.sqrt(np.mean(abs(x)**2))
for tag,D in [('a',220),('a',300),('c',220),('d',300)]:
    name=Path(f'../freefall/data/w_{tag}_{D}_0_reverse_2_0.05_1100.npz')
    path=Path(f'boost_{tag}_{D}_9.npz')
    if not name.exists() or not path.exists():continue
    obs=np.load(name);pred=np.load(path)
    assert np.array_equal(obs['t'],pred['t'])
    for mode in ['lab','boost']:
        for l in range(1,7):
            y=obs[f'{mode}_64_{l}']/obs[f'{mode}_64_0']
            q=pred[f'{mode}_{l}']/pred[f'{mode}_0']
            print('tag D mode ell RMSobs relerr normalized dot',tag,D,mode,l,norm(y),norm(y-q)/norm(y),np.vdot(y,q).real/np.linalg.norm(y)/np.linalg.norm(q))
