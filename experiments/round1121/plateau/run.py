import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
amp=.009208151015845567
cases={'f':(1,70,amp),'s':(2,70,amp),'m':(2,70/((1+np.sqrt(5))/2),amp),'blank':(0,70,0)}
jobs=[]
for h,d in [(1,.1),(1,.05),(.5,.05)]:
 for name in cases:
  if name!='blank':jobs.append((name,h,d,0,0))
  for sig in (200,600):
   for a in ([.001] if name=='blank' else [.001,-.001]+([.0001,-.0001] if d==.1 else [])):
    jobs.append((name,h,d,a,sig))
def label(x,h,d,a,sig):
 return f'data/{x}_{h}_{d}_{a}_{sig}'
def run(job):
 name,h,d,a,sig=job
 k,w,A=cases[name]
 p=label(*job)
 with open(p+'.bin','wb') as f,open(p+'.energy','wb') as g:
  subprocess.run(['./plateau',*map(str,[k,0,w,A,h,d,a,sig or 600])],stdout=f,stderr=g,check=True)
 print(p,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,jobs))
