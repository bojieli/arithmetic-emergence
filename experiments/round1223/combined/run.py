from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess
def cases():
 for h in [.25,.125]:
  for a in [.0625,1]:
   for r in [1,.8,1.25]:
    for abelian in range(1+int(h==.25)):yield h,a,r,abelian
def area(r):return r-1+(181/462)*(r-1)**2
def name(h,a,r,abelian):return Path(f'data/{h}_{a}_{r}_{abelian}.npz')
def run(key):
 h,a,r,abelian=key;fn=name(*key)
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./combined',*map(str,[1,12,1,h,4,0,128,96,a,1,r,0,abelian])]).splitlines())
 assert q.shape==((1409 if r==1 else 1025),21) and np.isfinite(q).all()
 np.savez_compressed(fn,q=q);print(key,flush=True)
if __name__=='__main__':
 p=np.polynomial.Polynomial([0,0,0,10,-15,6]);print((p*p).integ()(1),181/462)
 assert abs((p*p).integ()(1)-181/462)<1e-12
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,cases()))
