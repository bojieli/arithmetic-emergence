import sys,numpy as np,os
from pathlib import Path
dest=Path.cwd()
os.chdir('../../round976/stationary')
sys.path.insert(0,'.')
from freeze import forecast as compute
out=[]
for q in 'lmp':
 odd,even,*_=compute(q)
 result=np.array([(even/4+s*odd/2)[992:1073,1:].mean(0) for s in (1,-1)])
 print(q,'half strength predicted pair and inverse, raw and corrected',result)
 out.append(result)
np.save(dest/'expected.npy',np.stack(out,axis=1))
