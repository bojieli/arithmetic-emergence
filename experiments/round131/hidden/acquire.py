from pathlib import Path
from array import array
import json,subprocess,tempfile,sys
def groups():
 for q in [1,-1,0]:
  jobs=[]
  for a in range(-1,5):
   for b in range(-1,5):
    jobs.append((a,b,0,.001,0,32))
    for k in range(5):
     jobs.append((a,b,k,.001,.05,32))
     if q==1 and min(a,b)>=0:jobs.append((a,b,k,0,.05,32))
     if q==1 and a==2 and b>=0:jobs.extend((a,b,k,.001,.05,n) for n in [16,64])
  yield (1,q),jobs
 for L in [16,32]:
  jobs=[]
  for a in range(5):
   jobs.append((a,2,0,.001,0,32))
   jobs.extend((a,2,k,.001,.05,32) for k in range(5))
  yield (L,1),jobs
if __name__=='__main__':
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/run'
  subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
  Path('gradient.log').write_bytes(subprocess.check_output([exe,'check']))
  for group,jobs in groups():
   inputs=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(jobs)*16*group[0]
   raw.extend(v);print(group,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('profiles.bin').write_bytes(raw.tobytes())
