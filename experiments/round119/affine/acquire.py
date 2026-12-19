from pathlib import Path
from array import array
import subprocess,tempfile,sys,json
def allcases():
 both=[(a,b) for a in [1,2] for b in range(5)]+[(-1,1),(1,-1)]
 for p,q in [(9,1),(9,-1),(9,0),(5,1),(5,0)]:
  jobs=[]
  for eps in [1,.125,.03125]:
   for full in ([0,1] if p==9 else [0]):
    pairs=[(a,b) for a in range(-1,p) for b in range(-1,p)] if p==9 and q==1 and full==1 and eps!=.03125 else both
    jobs.extend((a,b,.1,2,eps,full,.001) for a,b in pairs)
    if q==1:
     jobs.extend((1,1,e,2,eps,full,.001) for e in [.05,.025])
     jobs.extend((1,b,.1,2,eps,full,0) for b in [0,1])
  yield (p,80 if p==9 else 12,q,10),jobs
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
  Path('profiles.bin').write_bytes(raw.tobytes())
