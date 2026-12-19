from pathlib import Path
import math,cmath,subprocess,tempfile,sys,json
from array import array
def cases():
 for p,q in [(9,1),(9,-1),(9,0),(15,1)]:
  yield (p,40,q,10.),[(a,b) for a in range(-1,p) for b in range(-1,p)]
 for p,n,e,q in [(21,40,10.,1),(25,40,10.,1),(9,80,8.,1),(15,80,16.,-1),(9,40,2.,1)]:
  d=next(x for x in range(2,p) if p%x==0)
  yield (p,n,q,e),[(-1,-1),(-1,1),(1,-1),(0,0),(0,1),(1,0),(1,1),(p-1,p-1),(p-1,0),(d,p//d),(p//d,d),(1,p//d),(d,1)]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','full.cpp','-o',exe],check=True)
  ans=array('d')
  for (p,N,q,e),pairs in cases():
   data=f'{p} {N} {q} {e} {len(pairs)}\n'+''.join(f'{a} {b}\n' for a,b in pairs)
   ans.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(p,N,q,e,len(pairs),len(ans),flush=True)
  if sys.byteorder!='little':ans.byteswap()
  Path('profiles.bin').write_bytes(ans.tobytes())

