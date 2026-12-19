from pathlib import Path
import os,sys,subprocess,time
def schedule():
 for rank in range(24):
  h,d=[(1,.125),(1,.0625),(.5,.0625)][rank%3]
  for s in [1.25,1.5]:yield rank,(s,h,d,[1,1.025,1.05,1.075,1.10,1.15,1.20,1.25][rank//3],1,84)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 pid=int(Path(f'/dev/shm/ae1341/gpu{gpu}.pid').read_text())
 while True:
  try:
   if not Path(f'/proc/{pid}/cwd').samefile('/dev/shm/ae1341'):break
  except FileNotFoundError:break
  time.sleep(2)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  if not Path(tag+'.raw').exists():
   with open(tag+'.binary','wb') as f:subprocess.run(['./coupling',*map(str,job)],stdout=f,check=True)
   os.rename(tag+'.binary',tag+'.raw')
  with open(tag+'.part','w') as f:
   subprocess.run(['python3','analyze.py',tag+'.raw',str(job[1]),str(job[2]),str(job[-1])],stdout=f,check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
