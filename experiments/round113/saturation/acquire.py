import tempfile,subprocess,json,sys
from array import array
from pathlib import Path
def allcases():
 for p,n,q,levels in [(5,24,1,[10,54,100,200]),(5,12,-1,[10]),(9,80,1,[12]),(15,80,1,[12]),(9,80,-1,[12])]:
  yield (p,n,q),[(a,b,e,2) for e in levels for a in range(-1,p) for b in range(-1,p)]
 special=[(-1,-1),(-1,1),(1,-1),(0,0),(1,0),(8,0),(1,1),(4,2),(3,3),(1,3),(8,8)]
 yield (9,80,1),[(a,b,e,2) for e in [2,4,8,16,24,40,64,100,200] for a,b in special]
 for p,n in ((5,24),(9,80)):
  yield (p,n,1),[(1,1,e,2) for e in [.25,.5,1,2,4,8]]
 for p,n in ((5,12),(9,80)):
  yield (p,n,1),[(1,b,e,128) for b in ([1] if p==5 else [1,0]) for e in [10 if p==5 else 12,50,100,200]]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','sim.cpp','-o',exe],check=True)
  ans=array('d')
  for (p,N,q),pairs in allcases():
   data=f'{p} {N} {q} {len(pairs)}\n'+''.join(f'{a} {b} {e} {T}\n' for a,b,e,T in pairs)
   ans.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(p,N,q,len(pairs),len(ans),flush=True)
  if sys.byteorder!='little':ans.byteswap()
  Path('profiles.bin').write_bytes(ans.tobytes())

