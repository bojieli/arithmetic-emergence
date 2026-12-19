import numpy as np,base64,json,subprocess,concurrent.futures,zlib
from pathlib import Path
base=Path('../../round1722/frozen')
code=(base/'remote.py').read_text().split('def sample')[0]+'''
import zlib,base64
a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
rows=json.loads(Path(name).read_text())['rows']
out=[]
for site in ['core','sensor']:
 g=features(a,rows,site,.5,count)
 assert all(r[-1] for r in g)
 out.append([np.column_stack([y,f.reshape(len(t),8),t]) for y,f,t,ok in g])
print(hashlib.sha256(a).hexdigest())
print(base64.b64encode(zlib.compress(np.array(out,dtype='<f8').tobytes(),1)).decode())
'''
def get(seed):
 f,=Path('../../round1676/late/results').glob(f'*/1.25_0.5_0.125_1_1_{seed}.out')
 src=f'name={f.name!r}\ncount={3 if seed==4401 else 1}\n'+code
 cmd='cd /dev/shm/ae1676 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 lines=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd],timeout=170).splitlines()
 assert lines[-2].decode()==json.loads(f.read_text())['sha256']
 return np.frombuffer(zlib.decompress(base64.b64decode(lines[-1])),dtype='<f8').reshape(2,-1,35945,11)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 records=np.concatenate(list(pool.map(get,[4401,4404,4405,4406,4407,4408])),axis=1)
from scipy.optimize import linprog
def memory(Y,f,tau):
 dt=np.diff(Y,axis=1)
 assert dt.min()>0
 weight=np.exp(-dt/tau)
 m=np.zeros_like(f)
 for j in range(1,Y.shape[1]):
  h=dt[:,j-1,:,None]*.5
  m[:,j]=weight[:,j-1,:,None]*(m[:,j-1]+h*f[:,j-1])+h*f[:,j]
 return m
s=Path('../../round1754/common/audit.py').read_text()
exec(s[s.index('def maximum'):s.index('def evaluate')])
def fit(data,lag,cap):
 c=np.zeros((2,6));E=0.;cuts=[]
 for step in range(120):
  old=len(cuts)
  for y,f,t in data:
   e=y-t[:,None]
   p,q=(e+(f*c).sum(2)).T
   for w,v in zip(np.array([[1,0],[0,1],[1,-1]]),[p,q,p-q]):
    if cap:
     j=int(abs(v-v[0]).argmax())
     if abs(v[j]-v[0])>cap+1e-8:
      u=w*np.sign(v[j]-v[0])
      cuts.append(np.r_[(u[:,None]*(f[j]-f[0])).ravel(),0,cap-u@(e[j]-e[0])])
    for sign in [1,-1]:
     h=sign*v-E*t*1e-6
     z=h[lag:]-np.minimum.accumulate(h[:-lag])
     j=int(z.argmax())+lag
     if z[j-lag]<1e-7:continue
     i=int(h[:j-lag+1].argmin())
     u=w*sign*1e6/(t[j]-t[i])
     cuts.append(np.r_[(u[:,None]*(f[j]-f[i])).ravel(),-1,-u@(e[j]-e[i])])
  if old==len(cuts):break
  A=np.array(cuts)
  r=linprog(np.r_[np.zeros(12),1],A_ub=A[:,:-1],b_ub=A[:,-1],bounds=([(-1000,1000)]*2+[(-2,2)]*4)*2+[(0,None)],options={'primal_feasibility_tolerance':1e-9})
  assert r.success,r.message
  E=float(r.fun);c=r.x[:-1].reshape(2,6)
 else:raise AssertionError()
 peak=rate=0.;forward=True
 for y,f,t in data:
  obs=y+(f*c).sum(2)
  forward &= bool(np.diff(obs,axis=0).min()>0)
  p,q=obs.T
  for v in [p-t,q-t,p-q]:
   peak=max(peak,float(abs(v-v[0]).max()))
   rate=max(rate,maximum(v,t,lag)[0])
 assert abs(rate-E)<.002 and (not cap or peak<=cap+1e-7)
 return dict(c=c.tolist(),peak=peak,rate=rate,lower=E,forward=forward,steps=step)
out={}
for site,block in zip(['core','sensor'],records):
 base=block[:,:,2:10].reshape(len(block),-1,2,4)
 f=np.concatenate([base,memory(block[:,:,:2],base[:,:,:,:2],144)],axis=3)
 data=list(zip(block[:,:,:2],f,block[:,:,10]))
 for label,lag,cap in [('144',288,None),('300',600,None),('cap',600,.11)]:
  r=fit(data,lag,cap)
  print(site,label,r['peak'],r['rate'],r['forward'],flush=True)
  out[site+label]=r
Path('fit.json').write_text(json.dumps(out))
