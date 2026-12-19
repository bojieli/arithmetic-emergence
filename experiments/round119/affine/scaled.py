from pathlib import Path
from array import array
import subprocess,tempfile,sys,json
def allcases():
 jobs=[]
 for i in range(5,13):
  eps=2**(-i)
  pairs=[(a,b) for a in range(-1,9) for b in range(-1,9)] if i==12 else [(a,b) for a in [1,2] for b in range(5)]+[(-1,1),(1,-1)]
  jobs.extend((a,b,.1*eps,2,eps,1,.001) for a,b in pairs)
 yield (9,80,1,10),jobs
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','sim.cpp','-o',exe],check=True)
  raw=array('d')
  for g,jobs in allcases():
   data=' '.join(map(str,(*g,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
   raw.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(g,len(jobs),len(raw),flush=True)
  if sys.byteorder!='little':raw.byteswap()
  Path('scaled.bin').write_bytes(raw.tobytes())
