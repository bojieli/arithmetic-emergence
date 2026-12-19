import sys,os,time,subprocess
from pathlib import Path
def jobs():
 for T,seeds,steps,exps,norms in [(100,8,[.025],[6],[0]),(100,8,[.025],[6,3,9],[0,1]),(100,4,[.0125],[6],[0,1]),(1000,8,[.025],[6],[0,1]),(1000,4,[.0125],[6],[0,1])]:
  for seed in range(1,seeds+1):
   for d in steps:
    for ex in exps:
     for en in norms:
      for n in [101,51,41,31,25,19,15,11]:
       yield n,T,d,seed,ex,en
def schedule():
 loads=[0.]*24
 for job in dict.fromkeys(jobs()):
  n,T,d,*_=job
  rank=loads.index(min(loads))
  loads[rank]+=((n*n+240)*(T+701)/801*T/d+750000)
  yield rank,job
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 for ri,job in schedule():
  if ri!=rank:continue
  n,T,d,s,ex,en=job
  if T==1000:
   pid=int(Path(f'/dev/shm/ae1267/gpu{gpu}.pid').read_text())
   while Path(f'/proc/{pid}/cmdline').exists() and b'queue.py' in Path(f'/proc/{pid}/cmdline').read_bytes():
    time.sleep(5)
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./band',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
