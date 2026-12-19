from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess
def cases():
 for h,d in [(.25,4),(.125,4),(.25,8)]:
  for chirp in ([1] if d==8 else [1,0,-1]):
   for r in [1,.8,1.25]:yield h,d,r,chirp
def area(r):return r-1+(181/462)*(r-1)**2
def name(h,d,r,chirp):return Path(f'data/{h}_{d}_{r}_{chirp}.npz')
def run(key):
 h,d,r,chirp=key;fn=name(*key)
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./focus',*map(str,[1,12,1,h,d,0,128,96,.0625,1,r,0,0,chirp])]).splitlines())
 assert q.shape==((1409 if r==1 else 1025),21) and np.isfinite(q).all()
 np.savez_compressed(fn,q=q);print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
