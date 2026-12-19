from pathlib import Path
from array import array
import subprocess,tempfile,sys,json
def groups():
 for q in [1,-1,0]:
  rows=[]
  for d in ([1,8,32,64] if q==1 else [8]):
   for a in range(-1,5):
    for b in range(-1,5):
     for g,pr in [(0,.1),(.001,0),(.001,.1)]:
      for law in [0,2]:rows.append((a,b,d,law,0,g,pr,32*d))
  yield (0,5,q),rows
 yield (1,10,1),[(a,b,2,l,0,.001,.1,8) for a,b in [(2,0),(2,2),(-1,-1)] for l in range(3)]
 yield (0,5,1),[(a,b,2,l,0,.001,.1,8) for a,b in [(2,0),(2,2),(-1,-1)] for l in range(3)]
 for d in [1,2,4,8]:
  rows=[]
  for l in range(3):
   for offset in [-1,1]:
    for a,b,g in [(2,0,.001),(2,1,.001),(2,2,.001),(2,-1,.001),(-1,2,.001),(-1,-1,.001),(2,2,0)]:
     rows.append((a,b,d,l,offset,g,.1,16*d))
  yield (0,50*d,1),rows
if __name__=='__main__':
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/run'
  subprocess.run(['c++','-std=c++17','-O3','joint.cpp','-o',exe],check=True)
  for group,rows in groups():
   inputs=' '.join(map(str,(*group,len(rows))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in rows)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(rows)*18*(6 if rows[0][-1]==32*rows[0][2] else 5 if group[1]>=50 else 3)
   raw.extend(v);print(group,len(rows),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('profiles.bin').write_bytes(raw.tobytes())
