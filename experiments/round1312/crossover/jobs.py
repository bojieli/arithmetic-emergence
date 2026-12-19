from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  for n in [25,51,101]:
   yield rank,(n,1000,[.025,.0125][rank%2],([1]+list(range(9,20)))[rank//2])
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1311/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1311'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./crossover',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
