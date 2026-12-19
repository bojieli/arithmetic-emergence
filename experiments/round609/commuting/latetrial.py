import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
def job(j):
 name,q,h,dt,R,T=j
 y=np.frombuffer(subprocess.check_output(['./late',str(q),str(dt),str(h),str(R),str(T),name+'.bin']),np.complex128)
 np.savez_compressed(f'late_{name}_{q}_{h}_{dt}_{R}_{T}.npz',z=y)
 print(j,len(y),flush=True)
with ThreadPoolExecutor(6) as p:list(p.map(job,[('mixed_uniform',0,1,.1,200,600000),('mixed_uniform',0,1,.05,200,600000),('pure_uniform',0,1,.1,200,800000),('weak_uniform',0,1,.1,200,800000),('mixed_uniform',0,.5,.05,200,600000),('mixed_uniform',0,1,.1,400,600000)]))
