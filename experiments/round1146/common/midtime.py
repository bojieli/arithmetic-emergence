import numpy as np
import spatial,common
from pathlib import Path
def read(group,tag):
 assert group=='midtime'
 root=Path('../../round1161/'+('wide' if tag=='wide' else 'pair')+'/compact')
 q=np.load(root/(tag+'-modes.npz'))['nominal']
 T,h,dt,v,b=np.load(root/(tag+'.npz'))['params']
 assert h==2/3 and dt==.025 and b==1
 return common.phase(q[:,5]+1j*q[:,6]),np.arange(len(q))*np.sqrt(1-v*v)
if __name__=='__main__':
 spatial.paths['midtime']=['rest','axial','wide']
 spatial.read=read
 spatial.transfer('midtime')
 import refit,origins
 from functools import lru_cache
 @lru_cache(None)
 def dataset(name):return read(*name.split(':'))
 common.raw=refit.dataset=origins.dataset=dataset
 refit.cycle.__globals__['raw']=dataset
 refit.run('midtime')
 for stride in [4,1]:origins.cover('midtime',stride,500)
