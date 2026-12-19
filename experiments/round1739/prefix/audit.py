from pathlib import Path
import numpy as np,subprocess,base64,zlib,json,itertools,concurrent.futures,os,time,sys
roots=[Path('../../round1724/population'),Path('../../round1727/forecast')]
cache={}
def fetch(f):
 host=f.parent.name;run=f.parts[-3];root=f.parents[3]
 src=(root/'remote.py').read_text().split('def sample')[0]+f'name={f.name!r}\n'+Path('remote.end').read_text()
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 r=subprocess.run(['mier-connect','ssh',host,'--',cmd],stdout=subprocess.PIPE,timeout=300)
 assert r.returncode==0
 lines=r.stdout.splitlines()
 folder={'1676':'late','1692':'pair','1707':'isolated','1710':'quarter','1726':'early'}[run]
 assert lines[-2].decode()==json.loads((Path('../../round'+run)/folder/'results'/host/f.name).read_text())['sha256']
 a=np.frombuffer(zlib.decompress(base64.b64decode(lines[-1])),dtype='<f8').reshape(2,5,35945,3)
 return f,a
def maximum(e,t):
 r=0.;w=(0.,0,1200)
 for s in (1,-1):
  v=e*(s*1e6)
  for _ in range(40):
   u=v-r*t
   z=u[1200:]-np.minimum.accumulate(u[:-1200])
   j=int(z.argmax())+1200
   if z[j-1200]<1e-5:break
   i=int(u[:j-1199].argmin())
   r=float((v[j]-v[i])/(t[j]-t[i]))
   w=(r,i,j)
  else:raise AssertionError()
 return w
def evaluate(files):
 with concurrent.futures.ThreadPoolExecutor(3) as p:
  for f,a in p.map(fetch,files):cache[f]=a
 out=[]
 k=8592
 u=(np.arange(k+1)-k/2)*.5
 for si,site in enumerate(['core','sensor']):
  a=np.stack([cache[f][si] for f in files])
  assert np.all(a[...,0]==a[:1,...,0])
  for arm in range(5):
   t=a[0,arm,:,0]
   assert np.max(abs(t[:k+1]-1204-.5*np.arange(k+1)))<1e-7
   y=a[:,arm,:,1:]
   rate=(u[None,:,None]*y[:,:k+1]).sum(1)/(u@u)
   assert np.all(rate>0)
   for adj in (False,True):
    x=y.copy()
    if adj:x[:,k:]=y[:,k:k+1]+(y[:,k:]-y[:,k:k+1])/rate[:,None,:]
    e=x-t[None,:,None]
    e-=e[:,:1].copy()
    peak=float(np.ptp(e,axis=(0,2)).max())
    errors=[];gate=True
    for i,f in enumerate(files):
     row=next(r for r in json.loads(f.read_text()) if r['site']==site and r['i']==arm and r['n']==4)
     gate &= row['valid'] and row['forward'] and bool(np.all(np.diff(x[i],axis=0)>0))
     p,q=e[i].T
     err=[maximum(v,t)[0] for v in (p,q,p-q)]
     if not adj:assert np.max(abs(np.array(err)-row['short']))<1e-5
     errors.append(err)
    out.append(dict(site=site,arm=arm,adj=adj,peak=peak,gate=gate,errors=errors,rates=rate.tolist()))
 return out
def sync():
 groups={}
 for root in roots:
  for f in root.glob('results/*/*/*.out'):
   groups.setdefault(f.parts[-3]+'_'+f.stem.rsplit('_',1)[0],[]).append(f)
 for tag,files in sorted(groups.items()):
  files.sort()

  dest=Path(tag+'.json');names=[str(x) for x in files]
  if dest.exists() and json.loads(dest.read_text())['files']==names:continue
  rows=evaluate(files)
  tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(dict(files=names,rows=rows)));tmp.replace(dest)
  print(tag,len(files),max(r['peak'] for r in rows),flush=True)
  cache.clear()
if __name__=='__main__':sync()
