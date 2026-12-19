from pathlib import Path
import os,sys,subprocess,time
def schedule():
 grids=[(4,1,.0625),(6,1,.0625),(8,1,.0625),(8,.5,.03125)]
 for rank in range(24):yield rank,(*grids[0],0,0,rank+41)
 for rank in range(24):
  for grid in grids:yield rank,(*grid,[.05,-.05,.15,-.15,.30,-.30][rank//4],rank%4,rank+41)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1295/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1295'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./combined',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
