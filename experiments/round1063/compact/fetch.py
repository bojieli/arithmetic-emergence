import sys,numpy as np,subprocess,shlex,hashlib
from pathlib import Path
from io import BytesIO
def ssh(host,cmd):
 assert host in ('cloudml2','cloudml3','cloudml4','cloudml5')
 return subprocess.check_output(['mier-connect','ssh',host,'--',cmd])
src=Path('../../round957/volume/score.py').read_text()
src='import numpy as np\n'+src[src.index('def center'):src.index('def measure')]
exec(src)
def reduce(v):return np.array([center(v,r,2) for r in [28,36,42]])
def test():
 f=Path('../../round1046/mixed/rest_m200_.04_720_2.vol.npy')
 code=src+f'\nv=np.load("{f.name}")\nprint(np.array([center(v,r,2) for r in [28,36,42]]).tolist())'
 import json
 z=json.loads(ssh('cloudml3','cd /public-tools/r1046 && python3 -c '+shlex.quote(code)))
 err=np.max(abs(reduce(np.load(f))-z))
 print('max cross system difference',err)
 assert err<1e-12
def get(n,host,folder):
 code=src+'''
from pathlib import Path
import io,sys,hashlib
d={}
for f in Path('.').glob('*_*.txt'):
 if len(f.stem.split('_'))!=5 or f.stem.split('_')[-2] not in ('720','960'):continue
 v=np.load(f.with_suffix('.vol.npy'),mmap_mode='r')
 assert v.shape==(int(f.stem.split('_')[-2])+1,25,241)
 d[f.stem+'.centers.npy']=np.stack([center(v,r,2) for r in [28,36,42]])
 for k in [f,f.with_suffix('.npy')]:d[str(k)]=np.frombuffer(k.read_bytes(),dtype='u1')
 d[f.stem+'.sha256']=np.frombuffer((hashlib.sha256(f.with_suffix('.vol.npy').read_bytes()).hexdigest()+'  '+str(f.with_suffix('.vol.npy'))+'\\n').encode(),dtype='u1')
buf=io.BytesIO()
np.savez_compressed(buf,**d)
sys.stdout.buffer.write(buf.getvalue())
'''
 base=Path(f'../../round{n}/{folder}')
 assert base.is_dir()
 z=np.load(BytesIO(ssh(host,f'cd /public-tools/r{n} && python3 -c '+shlex.quote(code))))
 for name in z.files:
  assert Path(name).name==name
  f=base/name
  if name.endswith('.centers.npy'):
   a=BytesIO();np.save(a,z[name]);data=a.getvalue()
  else:data=z[name].tobytes()
  if f.exists():assert f.read_bytes()==data
  else:f.write_bytes(data)
  print(f,len(data))
if __name__=='__main__':
 if len(sys.argv)==1:test()
 else:
  n,folder,*hosts=sys.argv[1:]
  for h in hosts:get(int(n),h,folder)
