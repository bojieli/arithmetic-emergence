import numpy as np,csv,subprocess,concurrent.futures
from pathlib import Path
from run import mass
def jobs():
 for T in (8000,16000):
  for l in (1,2):
   for a in (0,.5):
    yield (l,1,.125,T,8192,a,0)
   yield (l,1,.125,T,8192,.5,1)
 for l in (1,2):
  for h,dt,L in [(1,.03125,8192),(1,.0625,8192),(.5,.125,8192),(1,.125,16384)]:
   for a in (0,.5):
    yield(l,h,dt,16000,L,a,int(a!=0))
  yield(l,1,.125,16000,8192,-.5,1)
def path(job):return 'real_'+'_'.join(map(str,job))+'.out'
def run(job):
 l,h,dt,T,L,a,q=job
 with open(path(job),'w') as f:
  subprocess.run(['./force',*map(str,(mass(l),h,dt,T,200,L,a)),*(['quad'] if q else [])],stdout=f,check=True)
 print(job,flush=True)
def score():
 with open('real.csv','w') as f:
  w=csv.writer(f)
  w.writerow('l h dt T L a quadratic ok endpoint peak minAmp maxWidth dQ jump retention rate proper error'.split())
  for job in jobs():
   l,h,dt,T,L,a,q=job
   if not a:continue
   t,x,phi,amp,Q,width,E,ret,jump=np.loadtxt(path(job),skiprows=1).T
   rest=np.loadtxt(path((l,h,dt,T,L,0,0)),skiprows=1).T
   v=np.diff(x)
   tau=np.sqrt(1-v*v).mean()
   rate=phi[-1]/rest[2,-1]
   ok=(abs(x[-1])<2 and max(abs(x))>400 and min(amp)>.5 and max(width)<1.5*width[0] and max(abs(Q-1))<1e-7 and max(jump)<np.pi and ret[-1]>.8)
   w.writerow([*job,int(ok),x[-1],max(abs(x)),min(amp),max(width)/width[0],max(abs(Q-1)),max(jump),ret[-1],rate,tau,rate-tau])
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,jobs()))
 score()
