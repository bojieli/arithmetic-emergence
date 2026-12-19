from pathlib import Path
import os,sys,subprocess,time
def schedule():
 # One cycle length and spacing per rank. Interleave sizes between hosts.
 for rank in range(24):
  n=[101,11,51,25,75,19,41,31][rank%8]
  h=[1,.5,.25][(rank//8+rank%8)%3]
  for dt in [.025,.0125,.00625]:
   yield rank,(n,1000,dt,h)
if __name__=='__main__':
 gpu,rank=map(int,sys.argv[1:])
 os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
 for ri,job in schedule():
  if ri!=rank:continue
  tag='_'.join(map(str,job))
  if Path(tag+'.out').exists():continue
  print('start',tag,time.time(),flush=True)
  with open(tag+'.part','w') as f:subprocess.run(['./refine',*map(str,job)],stdout=f,check=True)
  os.rename(tag+'.part',tag+'.out');print('done',tag,time.time(),flush=True)
