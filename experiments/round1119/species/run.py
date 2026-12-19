import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
A=.009208151015845567
phi=(1+np.sqrt(5))/2
cases={'first':(1,0,70,A),'second':(2,0,70,A),'scaled':(2,0,70/phi,A),'equalE':(2,0,70,A/phi),'mix1':(1,1,70,A),'mix2':(2,1,70,A)}
jobs=[]
for h,dt in [(1,.1),(1,.05),(.5,.05)]:
 for s in cases:
  if dt==.05 and s not in ['first','second','scaled']:continue
  for a in (0,.001,-.001):jobs.append((s,h,dt,a,600))
for s in ('first','second'):
 for a in (.001,-.001):jobs.append((s,1,.1,a,200))
for a in (.0001,-.0001):jobs.append(('second',1,.1,a,600))
def name(s,h,dt,a,sigma):
 return f'{s}_{h}_{dt}_{a}_{sigma}'
def run(job):
 s,h,dt,a,sigma=job;n=name(*job)
 with open('data/'+n+'.txt','wb') as f:
  proc=subprocess.run(['./field',*map(str,[*cases[s],h,dt,a,sigma])],stdout=f,stderr=subprocess.PIPE,check=True)
  if a==0:Path(n+'.energy').write_bytes(proc.stderr)
 print(n,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(5) as pool:list(pool.map(run,jobs))
