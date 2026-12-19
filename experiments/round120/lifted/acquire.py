from pathlib import Path
from array import array
import subprocess,tempfile,sys,json
def allcases():
 for p,d in [(25,10),(5,2),(9,10)]:
  for q in [1,-1,0]:
   jobs=[]
   for eps in ([.125,1/128] if p==25 else [1,.125,1/128]):
    if q!=1 and eps!=.125:continue
    for full in ([1,2] if p==25 and eps==.125 and q==1 else ([2] if p==25 else [1])):
     pairs=[(a,b) for a in range(-1,5) for b in range(-1,5)] if q==1 else [(1,0),(1,1),(2,4),(4,3),(-1,1),(1,-1)]
     jobs.extend((a,b,.1*eps,2,eps,full,.001) for a,b in pairs)
     if q==1:jobs.extend((2,b,.1*eps,2,eps,full,0) for b in [0,4])
   yield (p,80,q,d),jobs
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
