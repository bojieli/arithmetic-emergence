import numpy as np,subprocess,concurrent.futures
from pathlib import Path
def mass(l):
 r=np.arange(5)
 P=np.roll(np.eye(5),1,axis=1)
 H=(np.diag(4-2*np.cos(2*np.pi*l*r/5))-P-P.T)/8
 return np.sqrt(np.linalg.eigvalsh(H)[0])
def jobs():
 for l in (1,2):
  for T in (4000,8000):
   for h in (1,.5,.25):
    for a in (0,.65):
     yield (l,h,.25,T,200,16384,a,1)
  for dt,b,L,a,n in [(.125,200,16384,.65,1),(.125,200,16384,0,1),(.25,200,32768,.65,1),(.25,200,32768,0,1),(.25,200,16384,-.65,1),(.25,200,16384,.65,2),(.25,130,16384,.65,1),(.25,130,16384,0,1),(.25,300,16384,.65,1),(.25,300,16384,0,1)]:
   yield(l,.25,dt,8000,b,L,a,n)
def name(job):return '_'.join(map(str,job))+'.txt'
def run(job):
 l,*args=job
 subprocess.run(['./wave',str(mass(l)),*map(str,args),name(job)],check=True)
 print(job,flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  list(pool.map(run,jobs()))
