from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,numpy as np
def job(j):
 f,eps,dt=j
 file=f'nat_far{f}_{eps}_{dt}.npz'
 if Path(file).exists():return
 y=np.frombuffer(subprocess.check_output(['./native','../r501/'+f+'.bin','1',str(dt),'native',str(eps),'320','420000']),float).reshape(-1,5)
 np.savez_compressed(file,amp=y[:,0],z=y[:,1]+1j*y[:,2],v=y[:,3]+1j*y[:,4])
 print(file,y.shape,y[:,0].min(),flush=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(job,[(f,e,dt) for e,dt in [(.001,.1),(0,.1),(.001,.05),(0,.05)] for f in ['mixed']]))
