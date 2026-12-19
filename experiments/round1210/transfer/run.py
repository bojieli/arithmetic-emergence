import numpy as np, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
speeds=[.2,1/np.sqrt(5),.7,.85]
def name(j,r,k,s,c):return Path(f'data/{j}_{r}_{k}_{s}_{c}.npz')
def tasks():
 for j,r in [(3,8),(3,16),(4,8)]:
  for k in (1,2):
   for s in ([-1,1] if r==16 else [-1,1,0,3,2]):
    for c in range(2+(s>=0)):yield j,r,k,s,c
def run(a):
 j,r,k,s,c=a
 fn=name(*a)
 if fn.exists():return
 cmd=['./transfer',str(2.**-j),'1',str(int(s>=0)),'1',str(r),str(k),str(c),'12',str(speeds[s])]
 q=np.frombuffer(subprocess.check_output(cmd),dtype=float).reshape(1441,12)
 assert np.isfinite(q).all() and np.array_equal(q[:,0],np.arange(1441)/8)
 np.savez_compressed(fn,q=q)
 print(a,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,tasks()))
