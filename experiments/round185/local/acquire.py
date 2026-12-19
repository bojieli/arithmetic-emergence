import random,subprocess,tempfile,math,json,sys
from pathlib import Path
from array import array
from hashlib import sha256
sensors={'one':[0],'three':[20,0,5],'row':[0,5,10,15,20],'shift':[1,6,11,16,21],'full':list(range(25))}
def design():
 rng=random.Random(185557091)
 jobs=[(a,b,.032) for a in range(-1,5)for b in range(-1,5)]+[(2,b,0)for b in range(3)]
 rng.shuffle(jobs)
 for a,b,g in jobs:
  seed=rng.randrange(1000000,2000000000)
  x,y,z=[rng.uniform(-math.pi,math.pi)for _ in range(3)]
  yield (8,1,max(a,0),max(b,0),1,1,g,120,.15,1,26.2,1e-11,seed,x,y,(a>=0)+2*(b>=0),8.8,0,1176,max(a,0),-1,1,0,34,-1,'none',-1,z)
def acquire():
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/sim'
  subprocess.run(['c++','-std=c++17','-O3','send.cpp','-o',exe],check=True)
  with open('frames.bin','wb')as f:
   for i,args in enumerate(design()):
    raw=subprocess.check_output([exe,*map(str,args)])
    assert len(raw)==8*(1+125*73)
    f.write(raw);f.flush();print(i,flush=True)
def inputs(sensor):
 with open('frames.bin','rb')as f:
  while peak:=f.read(8):
   frame=[]
   for j in range(73):
    r=array('d',f.read(8*125))
    frame.append([list(r[5*i:5*i+5]) for i in sensor])
   yield frame
def commit():
 pred={}
 code=Path('blind.py').read_text()
 for name,sensor in sensors.items():
  with tempfile.TemporaryDirectory()as t:
   out=subprocess.check_output([sys.executable,'-I','-S','-c',code],input=json.dumps(list(inputs(sensor))).encode(),cwd=t)
   pred[name]=json.loads(out)
 b=json.dumps(pred,separators=(',',':')).encode()
 Path('predictions.json').write_bytes(b)
 Path('commit.sha256').write_text(sha256(b).hexdigest()+'  predictions.json\n')
if __name__=='__main__':
 if '--fresh' in sys.argv:acquire()
 commit()
