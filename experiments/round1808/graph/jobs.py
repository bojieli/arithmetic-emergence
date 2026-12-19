import os,sys,time,subprocess
from pathlib import Path
def schedule(rank):
 if rank==0:yield (.125,.0625,0)
 h,d=[(.125,.0625),(.25,.0625),(.125,.03125)][rank%3]
 yield h,d,4601+rank//3
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ.update(CUDA_VISIBLE_DEVICES=str(gpu),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
 root=Path('/dev/shm/ae1793')
 p=int((root/f'gpu{gpu}.pid').read_text())
 while Path(f'/proc/{p}/cwd').resolve()==root:time.sleep(2)
 for job in schedule(rank):
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  if not Path(tag+'.raw').exists():
   with open(tag+'.binary','wb') as f:subprocess.run(['./coupling',*map(str,job)],stdout=f,check=True)
   os.rename(tag+'.binary',tag+'.raw')
  with open(tag+'.part','w') as f:subprocess.run(['python3','analyze.py',tag+'.raw',str(job[-1])],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out')
  print('done',tag,time.time(),flush=True)
