from concurrent.futures import ThreadPoolExecutor
import subprocess, numpy as np
from pathlib import Path
def cases():
 for h,d in [(.25,4),(.125,4),(.25,8)]:
  for a in [1,.0625]:
   for eta in ([-1,0,.1,.7] if d==8 else [-1,0,.01,.05,.1,.25,.5,.7]):
    yield h,d,a,eta
def path(h,d,a,eta):return Path(f'data/{h}_{d}_{a}_{eta}.npz')
def run(key):
 h,d,a,e=key
 fn=path(*key)
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./couple',*map(str,[1,12,1,h,d,int(e>=0),128,96,a,1,max(0,e)])]).splitlines())
 assert q.shape==(865,16) and np.isfinite(q).all()
 np.savez_compressed(fn,q=q)
 print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
