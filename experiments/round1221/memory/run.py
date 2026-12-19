from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess
def cases():
 for h in [.25,.125]:
  for a in [1,.0625]:
   for r in [1,.8,1.25]:
    for sine in range(1+(r!=1)):yield h,a,r,sine
def area(r):return r-1+(181/462)*(r-1)**2
def ratio(r,sine):return r if not sine else 1+2*area(r)/(1+np.sqrt(1+1.5*area(r)))
def name(h,a,r,sine):return Path(f'data/{h}_{a}_{r}_{sine}.npz')
def run(key):
 h,a,r,sine=key;fn=name(*key)
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./memory',*map(str,[1,12,1,h,4,0,128,96,a,1,ratio(r,sine),sine])]).splitlines())
 assert q.shape==((1409 if r==1 else 1025),20) and np.isfinite(q).all()
 np.savez_compressed(fn,q=q);print(key,flush=True)
if __name__=='__main__':
 p=np.polynomial.Polynomial([0,0,0,10,-15,6]);print((p*p).integ()(1),181/462)
 assert abs((p*p).integ()(1)-181/462)<1e-12
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
