import sys,os
from pathlib import Path
root=Path('../../round136/reference').resolve()
sys.path.insert(0,str(root))
from self_acquire import selfsource, tasks, tempfile, json, subprocess, ThreadPoolExecutor,array
def times(D):return [round(D*12.8)/10,2*D]
def jobs():
 for D in [5,11,13]:
  for a,b in [(3,i)for i in range(-1,5)]+[(-1,3),(-1,-1),(3,1)]:
   yield D,8,1,a,b,1,1,.25,80,.15,.25,0,0,0,-63,0,-.49,.67,0
def cases():
 for i,job in enumerate(jobs()):
  yield job[:7]+(0 if i%9==8 else .001 if job[0]==5 else .25,)+job[8:]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/source'
  here=Path.cwd();os.chdir(root)
  src=selfsource().replace('nt=32*d;', 'int D=atoi(argv[19]);nt=10*D*d;').replace('X+5,','X+D,').replace('X-5,','X-D,').replace('n==0||n==12*d||n==24*d||n==32*d||n==nt','n==4*int(round(12.8*D))||n==nt')
  subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=src,text=True,check=True)
  os.chdir(here)
  def run(job):
   r=array('d',subprocess.check_output([exe,*map(str,job[1:]),str(job[0])]))
   assert len(r)==2*(1+4*job[1]*job[8]*5)
   return r
  raw=array('d')
  with ThreadPoolExecutor(3) as pool:
   for i,v in enumerate(pool.map(run,cases())):
    raw.extend(v);print(i,len(raw),flush=True)
  if sys.byteorder!='little':raw.byteswap()
  Path('held.bin').write_bytes(raw.tobytes())
