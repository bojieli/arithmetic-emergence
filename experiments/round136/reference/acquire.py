from concurrent.futures import ThreadPoolExecutor
from array import array
import json,sys
from build import *
def jobs():
 for name,ab,pil,spin in [('pilot',.25,1e-5,1),('moving',.25,0,1),('stopped',.25,0,0),('large',1.5,1e-5,1),('large_stop',1.5,0,0)]:
  for a in range(-1,5):
   for b in range(-1,5):
    yield (name,8,1,a,b,spin,1,.001,40,.15,ab,pil,0,0,0,0)
 for b in [0,1,2]:
  for name,d,q,g,L,pil,ps,bs,ox in [
    ('off',8,1,0,40,1e-5,0,0,0),('reverse',8,-1,.001,40,1e-5,0,0,0),('flat',8,0,.001,40,1e-5,0,0,0),
    ('false',8,1,.001,40,1e-5,1,0,0),('bphase',8,1,.001,40,1e-5,0,1,0),('shift',8,1,.001,40,1e-5,0,0,137),
    ('coarse',4,1,.001,40,1e-5,0,0,0),('fine',16,1,.001,40,1e-5,0,0,0),('length',8,1,.001,80,1e-5,0,0,0)]:
   yield (name,d,q,2,b,1,1,g,L,.15,.25,pil,ps,bs,ox,0)
def acquire(exe,job):
 v=array('d',subprocess.check_output([exe,*map(str,job[1:])]))
 assert len(v)==4*(1+2*job[1]*job[8]*5)
 return v
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=build(t)
  raw=array('d')
  with ThreadPoolExecutor(3) as pool:
   for i,v in enumerate(pool.map(lambda j:acquire(exe,j),jobs())):
    raw.extend(v)
    if i%12==0:print(i,len(raw),flush=True)
  if sys.byteorder!='little':raw.byteswap()
  Path('profiles.bin').write_bytes(raw.tobytes())
