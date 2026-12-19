from pathlib import Path
import os,sys,subprocess,time
def schedule():
 import itertools
 for rank,((h,d),seed) in enumerate(itertools.product([(1,.125),(1,.0625),(.5,.0625)],[1,2,3,4,5,6,7,8])):
  for mode in (1,2,0):yield rank,(1.25,h,d,0,1,seed,mode)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./parity',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
