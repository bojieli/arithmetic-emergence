from pathlib import Path
import os,sys,subprocess,time
def schedule():
 loads=[0]*24
 for dt in [.0125,.00625]:
  for n in [301,201,151,101]:
   for strength in [1,.5,2]:
    rank=loads.index(min(loads))
    loads[rank]+=(n*n+1000)/dt
    yield rank,(n,100,dt,1,strength)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./phase',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
