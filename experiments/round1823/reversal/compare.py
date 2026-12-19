from pathlib import Path
import hashlib,subprocess,base64,json,numpy as np
def trace(f,n):
 d=json.loads(f.read_text())
 assert len(d['rows'])==18 and all(r['valid'] for r in d['rows'] if r['stride']==4)
 cache=Path('traces')/(d['sha256']+'.npy')
 if cache.exists():return np.load(cache)
 b=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',f'base64 -w0 /dev/shm/ae{n}/{f.stem}.raw'],timeout=120)
 raw=base64.b64decode(max(b.splitlines(),key=len),validate=True)
 assert hashlib.sha256(raw).hexdigest()==d['sha256']
 data=np.frombuffer(raw,dtype='<f8')[:19201*78].reshape(19201,2,3,13)[::4]
 p=np.unwrap(np.angle(data[...,:12:2]+1j*data[...,1:12:2]),axis=0)
 rate=(p[1000,:,0]-p[200,:,0])/400
 y=(p[:,:,1:]-p[:,:,:1])/rate[:,None,:]
 x=(y[2700:4601]-y[1000]).reshape(1901,2,2,3,2).transpose(2,3,0,1,4).reshape(2,3,1901,4)
 i,j=np.triu_indices(4,1)
 result=x[...,i]-x[...,j]
 cache.parent.mkdir(exist_ok=True)
 np.save(cache,result)
 return result
for seed in [0,4705,4706,4707]:
 for h in [.125,.0625]:
  files=[]
  for a in [9,10,11]:
   base,k,n=(Path('../../round1818/duration'),721,1818) if not seed and a==10 else (Path('.'),seed*100+a,1823)
   fs=list(base.glob(f'results/*/{h}_0.03125_{k}.out'))
   assert len(fs)<2
   if fs:files.append((fs[0],n))
  if len(files)!=3:continue
  lo,ref,hi=[trace(*f) for f in files]
  norm=lambda z:np.linalg.norm(z,axis=(2,3))
  err=norm((hi-ref)+(lo-ref))/norm(hi-ref)
  print(seed,h,err.ravel(),err.max(),err.max()<.1,err.max()<.006)
