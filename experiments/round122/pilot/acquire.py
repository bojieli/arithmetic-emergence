from pathlib import Path
import subprocess,sys,tempfile,json
from array import array
def cases():
 for q in [1,-1,0]:
  rows=[]
  for d in ([1,8,32,128] if q==1 else [8,64]):
   for a in range(-1,5):
    for b in range(-1,5):
     rows.append((a,b,d,.001,.001,0,0,0,16*d))
     if q!=1:continue
     if min(a,b)>=0:
      rows.append((a,b,d,0,.001,0,0,0,16*d))
      rows.append((a,b,d,.001,0,0,0,0,16*d))
     if d==8:
      for pilot in [.00001,.0001,.01,.1]:
       rows.append((a,b,d,.001,pilot,0,0,0,16*d))
      rows.append((a,b,d,.001,.001,1,0,0,16*d))
      rows.append((a,b,d,.001,.001,0,2,3,16*d))
  yield (0,q),rows
def execute(exe,group,jobs):
 data=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
 return array('d',subprocess.check_output([exe],input=data.encode()))
def build(t):
 exe=t+'/run'
 subprocess.run(['c++','-O3','-std=c++17','tile.cpp','-o',exe],check=True)
 return exe
if __name__=='__main__':
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=build(t)
  for group,jobs in cases():
   raw.extend(execute(exe,group,jobs))
   print(group,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('profiles.bin').write_bytes(raw.tobytes())
