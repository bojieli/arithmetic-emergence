from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  h,d=[(1,.125),(1,.0625),(.5,.0625)][rank%3]
  yield rank,(1.25,h,d,3,1,153+rank//3)
  if rank in [9,10,11]:yield rank,(1.25,h,d,3,1,84)
  if rank in [2,5]:yield rank,(1.25,.25,.03125,3,1,84 if rank==2 else 153)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1349/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1349'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  if not Path(tag+'.raw').exists():
   with open(tag+'.binary','wb') as f:subprocess.run(['./equilibrium',*map(str,job)],stdout=f,check=True)
   os.rename(tag+'.binary',tag+'.raw')
  with open(tag+'.part','w') as f:
   subprocess.run(['python3','analyze.py',tag+'.raw',str(job[1]),str(job[2]),str(job[-1])],stdout=f,check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
