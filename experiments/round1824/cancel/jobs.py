import os,sys,time,subprocess
from pathlib import Path
def schedule(rank):
 order=[21,9,15,18,0,12,3,6]+[i for i in range(24) if i%3]
 j=order.index(rank)
 h=[.125,.0625,.25][(j//4)%3]
 yield h,.03125,(4708 if j>=12 else 0)*100+10*((j//2)%2)+j%2
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ.update(CUDA_VISIBLE_DEVICES=str(gpu),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
 root=Path('/dev/shm/ae1823')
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
