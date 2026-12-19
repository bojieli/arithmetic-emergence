from concurrent.futures import ThreadPoolExecutor
import os,subprocess
from pathlib import Path
def label(k,h,mode,e,dt=8,quality=2):
 return f'data/t{k}_{h}_{mode}_{e}_{dt}_{quality}.dat'
def task(args):
 k,h,mode,e,dt,q=args
 filename=label(*args)
 cmd=['./tilt',str(k),str(h),str(h/dt),str(mode),str(e),f'data/tilt{k}_{q}.bin']
 with open(filename+'.part','wb') as f:subprocess.run(cmd,stdout=f,check=True)
 os.replace(filename+'.part',filename)
 print(filename,flush=True)
jobs=[(k,h,m,e,8,2) for h in [.5,.25,.125,.0625,.03125] for m in [0,1,2] for k in (1,2) for e in [1,0]]
jobs+=[(k,.125,m,1,16,2) for m in [0,1,2] for k in (1,2)]
jobs+=[(k,.125,1,1,8,1) for k in (1,2)]
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
