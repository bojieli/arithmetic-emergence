import numpy as np
from pathlib import Path
rows=[]
for name,k in [('top',13),('high',1),('low',14),('bottom',7)]:
 p=Path(name+'.txt')
 if not p.exists() or not p.stat().st_size:continue
 d=np.loadtxt(p,ndmin=2)
 a=np.loadtxt('../../round676/contrast/'+p.name)
 n=min(len(a),len(d))
 assert np.allclose(a[:n,:8],d[:n,:8],atol=1e-8,rtol=1e-7)
 assert np.isfinite(d).all() and np.array_equal(d[:,0],np.arange(len(d))*50)
 print(name,n,'match','T',d[-1,0])
 if len(d)!=20001:continue
 b=np.loadtxt('../../round665/rotation/random665%02d_1e-05_.05.txt'%k)
 rows.append(np.hstack([d[1:,1:3].reshape(10,2000,2).mean(1),b[1:2001,5:7].reshape(10,200,2).mean(1)*4*np.pi]))
if len(rows)==4:
 a=np.array(rows)
 print('last columns xyz50 xyz100 radial50 radial100',a[:,-1])
 gap=a[:2].mean(0)/a[2:].mean(0)-1
 print('100k blocks',gap)
 print('pass',gap[-1,0]>0 and gap[-1,1]>.01)
