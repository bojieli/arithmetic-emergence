from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   for ell in (0,1,2):
    for full in (1,0):
     yield rank,(1.25,h,d,ell,full,rank+1)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1281/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1281'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./transverse',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
