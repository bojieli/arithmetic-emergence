from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess
def cases():
 for h,d in [(.25,4),(.125,4),(.25,8)]:
  for a in ([1] if d==8 else [1,.0625]):
   for r in [1,.8,1.25,.95]:yield h,d,a,r
def name(h,d,a,r):return Path(f'data/{h}_{d}_{a}_{r}.npz')
def run(key):
 h,d,a,r=key;fn=name(*key)
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./wave',*map(str,[1,12,1,h,d,0,128,96,a,1,r])]).splitlines())
 assert q.shape==((1409 if r==1 else 1025),20) and np.isfinite(q).all()
 np.savez_compressed(fn,q=q);print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
