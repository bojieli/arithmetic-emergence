import numpy as np,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def tasks():
 for j,d in [(3,4),(2,4),(4,4),(3,8)]:
  for W in ([12,6,8,16,24,36,48] if (j,d)==(3,4) else [12]):
   for kind in range(3):yield j,d,W,kind
def path(j,d,W,kind):return Path(f'data/{j}_{d}_{W}_{kind}.npz')
def run(key):
 j,d,W,kind=key;h=2.**(-j);n=round(1280/h)
 dest=path(*key)
 if dest.exists():return
 raw=np.frombuffer(subprocess.check_output(['./linear',*map(str,[h,W,kind,d])]),dtype=float)
 i=16*513;z=raw[i:i+8*n].reshape(2,2,2,n)
 t=np.r_[raw[:i],raw[i+8*n:]].reshape(-1,16)
 assert np.isfinite(raw).all() and np.all(t[:,0]==np.arange(1473)/4)
 np.savez_compressed(dest,q=t,z=z[:,:,0]+1j*z[:,:,1])
 print(key,t[-1,1],flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,tasks()))
