from mapping import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
from pathlib import Path
def cases():
 for j in [2,3,4]:
  for r in [.8,1.25,.95,1]:
   for m in [0,1]:
    yield (j,r,m,4,12,0)
    if j==3 and r in (.8,1.25):yield (j,r,m,8,12,0)
  for d in [0,1]:yield (j,1.25,0,4,36,d)
def name(key):return Path('data/'+'_'.join(map(str,key))+'.npz')
def run(key):
 f=name(key)
 if f.exists():return
 j,r,m,d,W,tilt=key
 h=2.**-j;x=np.arange(-640,640,h);n=len(x)
 fields=initial(x,r,W,tilt)
 pos,age,bg=paths(r)
 data=fields.tobytes()+pos.tobytes()
 y=np.frombuffer(subprocess.check_output(['./evolve',*map(str,[h,r,m,d])],input=data),dtype=float)
 assert np.isfinite(y).all()
 hist=y[:1025*15].reshape(1025,3,5)
 grid=y[1025*15:].reshape(5,-1)
 assert grid.shape==(5,n)
 sample=round(1/h)
 np.savez_compressed(f,hist=hist,grid=grid[:,::sample])
 print(key,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,cases()))
