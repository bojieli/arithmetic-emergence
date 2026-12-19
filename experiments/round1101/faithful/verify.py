import subprocess
from pathlib import Path
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from run import plan
from hashlib import sha256
def verify(z):
 i,j,k=z
 with open(f'{i}_{j}.bin','rb') as f:
  p=subprocess.check_output(['./multi','40000','1','.1','1600','70','1',str(k)],stdin=f)
 path=Path(f'{i}_{j}_{k}.txt')
 assert p==path.read_bytes()
 z=np.loadtxt(path);assert np.array_equal(z[:,0],np.arange(401)*100)
 print(path,sha256(p).hexdigest(),'exact bytewise rerun',flush=True)
with ThreadPoolExecutor(6) as pool:list(pool.map(verify,plan))
