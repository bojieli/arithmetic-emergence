from settings import *
def extra():
 for a in range(9):
  for b in range(9):yield setup(9,a,b,1)
 for a,b in [(3,3),(3,6),(6,6),(8,8),(2,1),(4,0),(4,7)]:yield setup(9,a,b,-1)
 for b in [0,2]:
  for mask in range(7):yield setup(9,8,b,1,mask)
  yield setup(9,8,b,1,7,0)
 for b in [0,1,2]:yield setup(11,10,b,1)
 yield setup(11,3,4,1)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as temp:
  exe=temp+'/difference'
  subprocess.run(['c++','-std=c++17','-O3','difference.cpp','-o',exe],check=True)
  d=array('d')
  cases=list(extra())
  for i in range(0,len(cases),6):
   d.extend(submit(exe,cases[i:i+6]))
   print(i,len(d),flush=True)
  if __import__('sys').byteorder!='little':d.byteswap()
  Path('difference.bin').write_bytes(d.tobytes())
