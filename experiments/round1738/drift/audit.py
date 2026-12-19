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
def evaluate(files):
 with concurrent.futures.ThreadPoolExecutor(3) as p:
  for f,a in p.map(fetch,[f for f in files if f not in cache]):cache[f]=a
 out=[]
 for si,site in enumerate(['core','sensor']):
  a=np.stack([cache[f][si] for f in files])
  assert np.all(a[...,0]==a[:1,...,0])
  e=a[...,1:]-a[...,0:1]
  e-=e[:,:,:1,:].copy()
  for arm in range(5):
   for adjusted in (False,True):
    v=e[:,arm]-e[:,0] if adjusted else e[:,arm]
    peak=float(np.ptp(v,axis=(0,2)).max())
    if not adjusted:
     x=a[:,arm,:,1:]-a[:,arm,:1,1:]
     assert abs(peak-np.ptp(x,axis=(0,2)).max())<1e-8
    out.append(dict(site=site,arm=arm,adjusted=adjusted,peak=peak,absolute=float(abs(v).max()),endpoint=float(abs(v[:,-1]).max()),within=float(abs(v[...,0]-v[...,1]).max())))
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
