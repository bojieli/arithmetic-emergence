from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  n=[101,19,51,31][rank%4]
  width=[70,49,98][rank//8]
  h=[1,.5][rank//4%2]
  for dt in [.025,.0125]:yield rank,(n,1000,dt,h,width)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1270/gpu{gpu}.pid').read_text())
 while True:
  try:
   if b'jobs.py' not in Path(f'/proc/{pid}/cmdline').read_bytes():break
  except FileNotFoundError:break
  time.sleep(3)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./focus',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
