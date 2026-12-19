from pathlib import Path
import hashlib,base64,json,subprocess,numpy as np
def evaluate(f,d):
 cache=Path('late')/(d['sha256']+'.json')
 if cache.exists():return json.loads(cache.read_text())
 b=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',f'base64 -w0 /dev/shm/ae1818/{f.stem}.raw'],timeout=100)
 raw=base64.b64decode(max(b.splitlines(),key=len),validate=True)
 assert hashlib.sha256(raw).hexdigest()==d['sha256']
 x=np.frombuffer(raw,dtype='<f8')[:19201*78].reshape(19201,2,3,13)[::4]
 assert np.isfinite(x).all() and 1200+72+x[2700:4601,:,:,-1].max()/np.sqrt(.95/4)<1350
 p=np.unwrap(np.arctan2(x[...,1:12:2],x[...,:12:2]),axis=0)
 slope=(p[1000,:,0]-p[200,:,0])/400
 y=(p[:,:,1:]-p[:,:,:1])/slope[:,None,:]
 y=(y[2700:4601]-y[1000]).reshape(1901,2,2,3,2).transpose(0,2,3,1,4).reshape(1901,2,3,4)
 i,j=np.triu_indices(4,1)
 z=y[...,i]-y[...,j]
 out={}
 for stop in [1870,2300]:
  v=z[:2*(stop-1350)+1]
  peaks=np.zeros((2,3,6))
  for lag in range(64,len(v)):
   peaks=np.maximum(peaks,abs(v[lag:]-v[:-lag]).max(axis=0)*(2e6/lag))
  out[str(stop)]=peaks.max(axis=2).tolist()
 cache.parent.mkdir(exist_ok=True)
 temp=cache.with_suffix('.tmp')
 temp.write_text(json.dumps(out))
 temp.replace(cache)
 return out
for f in sorted(Path('results').glob('*/*_72[01].out')):
 d=json.loads(f.read_text())
 rows=[r for r in d['rows'] if r['stride']==4]
 if len(rows)!=9 or not all(r['valid'] for r in rows):
  print(f.stem,'invalid');continue
 result=evaluate(f,d)
 for stop,values in result.items():
  print(f.stem,stop,'ppm by site',np.max(values,axis=0),flush=True)
