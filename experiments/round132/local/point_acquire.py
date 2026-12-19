from pathlib import Path
from array import array
import json,subprocess,tempfile,sys
def pointgroups():
 for L,q in [(20,1),(40,1),(20,-1),(20,0)]:
  jobs=[]
  for a in range(-1,5):
   for b in range(-1,5):
    for marker in [.05,.005]:
     jobs.append((a,b,0,.001,marker,32))
     if q==1 and min(a,b)>=0:jobs.append((a,b,0,0,marker,32))
  yield (L,q),jobs
if __name__=='__main__':
 s=Path('field.cpp').read_text().replace('double env=L==1?1.:1+.25*cos(dx*j);','double env=1;').replace('cos(delta*mod(w+shift))','cos(delta*mod(w+shift)+dx*j)')
 s=s.replace('t<=4*n','t<=2*n+4').replace('t==0||t==n||t==2*n||t==4*n','abs(t-2*n)==4||abs(t-2*n)<=1')
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/point'
  Path(t+'/point.cpp').write_text(s)
  subprocess.run(['c++','-std=c++17','-O3',t+'/point.cpp','-o',exe],check=True)
  for group,jobs in pointgroups():
   inputs=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(jobs)*20*group[0]
   raw.extend(v);print(group,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('point.bin').write_bytes(raw.tobytes())
