from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  h,dt=[(1,.0625),(.5,.03125)][rank%2]
  e,mode=[(.15,3),(.075,3),(.075,2),(-.075,2),(.15,5),(-.15,5)][rank//4]
  yield rank,(8,h,dt,e,mode,158,[50,60][rank//2%2])
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1516/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1516'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./combined',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
