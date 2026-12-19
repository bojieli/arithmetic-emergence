from duration import longest
from pathlib import Path
import gzip,numpy as np,subprocess,base64,zlib,json,itertools,concurrent.futures,os,time,sys
roots=[Path('../../round1745/transfer')]
cache={}
def fetch(f):
 host=f.parent.name;run=f.parts[-3];root=f.parents[3]
 src=(root/'remote.py').read_text().split('def sample')[0]+f'name={f.name!r}\n'+Path('remote.end').read_text()
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(gzip.compress(src.encode())).decode()+' | base64 -d | gzip -dc | OPENBLAS_NUM_THREADS=1 python3'
 r=subprocess.run(['mier-connect','ssh',host,'--',cmd],stdout=subprocess.PIPE,timeout=300)
 assert r.returncode==0
 lines=r.stdout.splitlines()
 folder={'1676':'late','1692':'pair','1707':'isolated','1710':'quarter','1726':'early','1730':'refinement'}[run]
 assert lines[-2].decode()==json.loads((Path('../../round'+run)/folder/'results'/host/f.name).read_text())['sha256']
 a=np.frombuffer(zlib.decompress(base64.b64decode(lines[-1])),dtype='<f8').reshape(2,5,35945,3)
 return f,a
def maximum(e,t,lag=1200):
 r=0.;w=(0.,0,1200)
 for s in (1,-1):
  v=e*(s*1e6)
  for _ in range(40):
   u=v-r*t
   z=u[lag:]-np.minimum.accumulate(u[:-lag])
   j=int(z.argmax())+lag
   if z[j-lag]<1e-5:break
   i=int(u[:j-lag+1].argmin())
   r=float((v[j]-v[i])/(t[j]-t[i]))
   w=(r,i,j)
  else:raise AssertionError()
 return w
def evaluate(files):
 with concurrent.futures.ThreadPoolExecutor(3) as p:
  for f,a in p.map(fetch,[f for f in files if f not in cache]):cache[f]=a
 out=[]
 for si,site in enumerate(['core','sensor']):
  for arm in range(5):
   t=cache[files[0]][si,arm,:,0]
   readings={};gate=True;absolute=0
   for f in files:
    d=cache[f][si,arm]
    assert np.array_equal(t,d[:,0]) and np.diff(t).min()>0
    row=next(r for r in json.loads(f.read_text()) if r['site']==site and r['i']==arm and r['n']==6)
    gate &= row['valid'] and row['forward']
    for m in [1,2]:
     key=f.stem.split('_')[-1]+'-'+str(m)
     assert key not in readings
     readings[key]=d[:,m]
     a=maximum(d[:,m]-t,t)[0]
     assert abs(a-row['short'][m-1])<1e-5
     absolute=max(absolute,a)
    assert abs(maximum(d[:,1]-d[:,2],t)[0]-row['short'][2])<1e-5
   (peak,i,j),who=max((maximum(v-t,t,600),k) for k,v in readings.items())
   rates={k:float(1e6*((v[j]-v[i])/(t[j]-t[i])-1)) for k,v in readings.items()}
   assert abs(abs(rates[who])-peak)<1e-4
   means=[float(np.mean([r for k,r in rates.items() if k.endswith(str(m))])) for m in [1,2]]
   worst=(-1.,);span=(-1.,);count=0
   for a,b in itertools.combinations(readings,2):
    delta=readings[a]-readings[b]
    ppm,p,q=maximum(delta,t,600)
    worst=max(worst,(ppm,a,b,1204+p*.5,1204+q*.5))
    length,p,q,rate=longest(delta,t)
    span=max(span,(length*.5,a,b,1204+p*.5,1204+q*.5,rate))
    assert abs(ppm-500)<1e-4 or (length>=600)==(ppm>500)
    count+=1
   out.append(dict(site=site,arm=arm,gate=gate,absolute=peak,who=who,start=1204+i*.5,end=1204+j*.5,rates=rates,means=means,worst=worst,span=span,count=count))
 return out
def sync():
 groups={}
 for root in roots:
  for f in root.glob('results/*/*/*.out'):
   groups.setdefault(f.parts[-3]+'_'+f.stem.rsplit('_',1)[0],[]).append(f)
 for tag,files in sorted(groups.items()):
  files.sort()
  if len(files)<2:continue
  dest=Path(tag+'.json');names=[str(x) for x in files]
  if dest.exists() and json.loads(dest.read_text())['files']==names:continue
  rows=evaluate(files)
  tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(dict(files=names,rows=rows)));tmp.replace(dest)
  print(tag,len(files),max(r['worst'] for r in rows),flush=True)
  cache.clear()
if __name__=='__main__':sync()
