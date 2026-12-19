from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess
def task(w):
    out=np.loadtxt(subprocess.check_output(['./signed','1','.05','1',f'w{w}.bin']).splitlines())
    np.savez_compressed(f'fine{w}.npz',t=out[:,0],Q=out[:,1],I=out[:,2])
with ThreadPoolExecutor(3) as pool:list(pool.map(task,[.407,.4089,.414]))
