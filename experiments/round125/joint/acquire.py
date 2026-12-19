from pathlib import Path
from array import array
import subprocess,sys,tempfile,json
def groups():
 for q in [1,-1,0]:
  jobs=[]
  for d in ([1,8,32,64] if q==1 else [8]):
   for a in range(-1,5):
    for b in range(-1,5):
     for g,pr in [(0,.1),(.001,0),(.001,.1)]:
      jobs.append(('main',a,b,d,g,.1,pr,1,0,0,1))
  if q==1:
   for a,b in [(-1,-1),(2,-1),(-1,0),(-1,1),(-1,2),(2,0),(2,1),(2,2)]:
    for tag,g,amp,pr,spin,phase in [('half',.0005,.1,.1,1,0),('negative',-.001,.1,.1,1,0),('double',.002,.1,.1,1,0),('small',.001,.05,.1,1,0),('strong',.001,.1,.2,1,0),('reverse',.001,.1,.1,-1,0),('phase',.001,.1,.1,1,.731)]:
     jobs.append((tag,a,b,8,g,amp,pr,spin,phase,0,1))
   for beta in [0,1]:
    jobs.append(('bias',-1,-1,8,0,0,0,1,0,.1,beta))
  yield q,jobs
def build(tmp,high=False):
 exe=tmp+'/tile'
 subprocess.run(['c++','-O3','-std=c++17','tile.cpp','-o',exe]+(['-DREAL=long double'] if high else []),check=True)
 return exe
def acquire(exe,q,jobs):
 inputs=f'{q} {len(jobs)}\n'+''.join(' '.join(map(str,j[1:]))+'\n' for j in jobs)
 raw=array('d',subprocess.check_output([exe],input=inputs.encode()))
 assert len(raw)==len(jobs)*6*18
 return raw
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe=build(tmp)
  raw=array('d')
  for q,jobs in groups():
   raw.extend(acquire(exe,q,jobs))
   print(q,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('profiles.bin').write_bytes(raw.tobytes())
