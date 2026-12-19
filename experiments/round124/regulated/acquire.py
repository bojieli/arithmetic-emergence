from pathlib import Path
import subprocess,sys,tempfile,json
from array import array
CSTAR=1.94576685434
def settings():
 return sorted({(8,n) for n in [50,100,200,400,800,1600]}|{(d,50*d) for d in [1,2,4,8,16,32,64,128]}|{(d,50*d//8) for d in [8,16,32,64,128]}|{(64,50),(128,100)})
def cases():
 for q in [1,-1,0]:
  rows=[]
  for d,N in settings():
   anchor=(d==8 and N in (50,400))
   if q!=1 and not anchor:continue
   for coeff in [0,1,CSTAR]:
    for a in range(-1 if q==1 else 0,5):
     for b in range(-1 if q==1 else 0,5):
      rows.append((a,b,d,.001,N,coeff,8*d,0))
      if anchor and q==1 and min(a,b)>=0:rows.append((a,b,d,0,N,coeff,8*d,0))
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
