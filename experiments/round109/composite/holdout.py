from acquire import *
def newcases():
 for p in [9,15]:
  yield (p,80,1,12.),[(a,b) for a in range(-1,p) for b in range(-1,p)]
 for p in [21,25,27]:
  for n,e,q in [(80,12.,1),(80,12.,-1),(160,13.,-1)]:
   d=next(x for x in range(2,p) if p%x==0)
   yield (p,n,q,e),[(-1,-1),(-1,1),(1,-1),(0,0),(0,1),(1,0),(1,1),(p-1,p-1),(p-1,0),(d,p//d),(p//d,d),(1,p//d),(d,1)]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','paired.cpp','-o',exe],check=True)
  ans=array('d')
  for (p,N,q,e),pairs in newcases():
   data=f'{p} {N} {q} {e} {len(pairs)}\n'+''.join(f'{a} {b}\n' for a,b in pairs)
   ans.frombytes(subprocess.check_output([exe],input=data.encode()))
   print(p,N,q,e,len(pairs),len(ans),flush=True)
  if sys.byteorder!='little':ans.byteswap()
  Path('holdout.bin').write_bytes(ans.tobytes())

