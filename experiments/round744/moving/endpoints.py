from pathlib import Path
import numpy as np
for f in sorted(Path('.').glob('*_240.txt')):
    a=np.loadtxt(f)
    m=np.loadtxt(f.with_suffix('.log'),usecols=(1,2,3,4,5))
    assert len(m)==2 and (m[:,0]==[0,240]).all()
    delta=a[[0,-1],1]-m[:,1]
    print(f.stem,'tap center minus full',*['%.6g'%q for q in delta],'min norm',a[:,3].min(),'max step',abs(np.diff(a[:,4])).max())
