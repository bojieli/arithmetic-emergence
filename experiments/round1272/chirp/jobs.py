from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  n=[101,11,75,19,51,31][rank%6]
  k=[1,.25,2,.5][rank//6]
  for d in [.025,.0125]:
   for h in [1,.5]:yield rank,(n,1000,d,h,k)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1271/gpu{gpu}.pid').read_text())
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
  with open(tag+'.part','w') as f:subprocess.run(['./chirp',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
