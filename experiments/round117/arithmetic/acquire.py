from pathlib import Path
from array import array
import subprocess,tempfile,sys,json
def allcases():
 for p,d in [(5,0),(9,2),(9,10),(15,10)]:
  n,e=(12,10) if p==5 else (80,12)
  for q in ([1,-1] if p==9 else [1]):
   jobs=[]
   for eps in ([0] if p==15 or q<0 else [1,.5,.25,.125,.0625,.03125,0]):
    if p==15: pairs=[(a,b) for a in [1,7,13] for b in [1,2,3,5]]
    elif q==1 and eps in [0,1]:pairs=[(a,b) for a in range(-1,p) for b in range(-1,p)]
    else:pairs=[(a,b) for a in [1,2] for b in range(5)]+[(-1,1),(1,-1)]
    for a,b in pairs:
     t=16 if p!=15 and q==1 and eps in [.25,.125,0] and a in [-1,1] and b in [-1,0,1,2] else 2
     jobs.append((a,b,e,t,eps))
   yield (p,n,q,d),jobs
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
