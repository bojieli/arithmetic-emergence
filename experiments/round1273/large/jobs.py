from pathlib import Path
import os,sys,subprocess,time
def schedule():
 loads=[0]*24
 for dt in [.025,.0125,.00625,.003125]:
  for n in [301,251,225,201,175,151,125,111,101,75,51,31]:
   for s in [.008,.012]:
    rank=loads.index(min(loads))
    loads[rank]+=(n*n+1000)/dt
    yield rank,(n,100,dt,s)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./large',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
