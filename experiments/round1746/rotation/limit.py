import numpy as np,base64,json,subprocess,concurrent.futures,zlib
from pathlib import Path
base=Path('../../round1724/population')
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
 early=seed==0
 if early:seed=4401
 f,=Path('../../round1726/early/results' if early else '../../round1676/late/results').glob(f'*/1.25_0.5_0.125_1_1_{seed}.out')
 src=f'name={f.name!r}\ncount={5 if early else 3 if seed==4401 else 1}\n'+(code.replace('13695,14260','6350,6915').replace('run!=1707','run!=1726') if early else code)
 cmd=('cd /dev/shm/ae1726' if early else 'cd /dev/shm/ae1676')+' && echo '+base64.b64encode(__import__('gzip').compress(src.encode())).decode()+' | base64 -d | gzip -dc | OPENBLAS_NUM_THREADS=1 python3'
 lines=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd],timeout=170).splitlines()
 assert lines[-2].decode()==json.loads(f.read_text())['sha256']
 return np.frombuffer(zlib.decompress(base64.b64decode(lines[-1])),dtype='<f8').reshape(2,-1,35945,11)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 records=np.concatenate(list(pool.map(get,[4401,4404,4405,4406,4407,4408])),axis=1)
 early=get(0)
 assert np.allclose(early[:,0],records[:,0],rtol=0,atol=1e-9)
 records=np.concatenate([records,early[:,1:]],axis=1)
from scipy.optimize import linprog
def memory(Y,f,tau):
 dt=np.diff(Y,axis=1)
 assert dt.min()>0
 weight=np.exp(-dt/tau)
 m=np.zeros_like(f,dtype=weight.dtype)
 for j in range(1,Y.shape[1]):
  h=dt[:,j-1,:,None]*.5
  m[:,j]=weight[:,j-1,:,None]*(m[:,j-1]+h*f[:,j-1])+h*f[:,j]
 return m
def fit(block,f):
 n=f.shape[-1]
 y=block[:,:,:2]-block[:,:,10:]
 y=y-y[:,:1]

 f=f-f[:,:1]
 scale=np.max(abs(f),axis=(0,1))
 f/=scale
 cuts=[];labels=[];c=np.zeros((2,n));bound=0
 for step in range(100):
  e=y+np.einsum('ijkl,kl->ijk',f,c)
  err=np.stack([e[:,:,0],e[:,:,1],e[:,:,0]-e[:,:,1]],axis=2)
  peak=float(np.max(abs(err)))
  if peak<=bound+1e-7:break
  for i in range(len(y)):
   for m,w in enumerate([[1,0],[0,1],[1,-1]]):
    j=int(abs(err[i,:,m]).argmax())
    if abs(err[i,j,m])<=bound+1e-7:continue
    v=np.sign(err[i,j,m])*np.array(w)
    cuts.append(np.r_[(v[:,None]*f[i,j]).ravel(),-1,-v@y[i,j]])
    labels.append([i,m,j,int(np.sign(err[i,j,m]))])
  A=np.array(cuts)
  r=linprog(np.r_[np.zeros(2*n),1],A_ub=A[:,:-1],b_ub=A[:,-1],bounds=[(None,None)]*(2*n)+[(0,None)],options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  assert r.success,r.message
  bound=float(r.fun);c=r.x[:-1].reshape(2,n)
 else:raise AssertionError()
 d=-r.ineqlin.marginals
 assert d.min()>=-1e-9 and abs(d.sum()-1)<1e-8 and abs(d@A[:,-1]+bound)<1e-8 and abs(d@A[:,:2*n]).max()<1e-8
 return dict(lower=bound,upper=peak,c=(c/scale).tolist(),scale=scale.tolist(),support=[(labels[i],float(d[i]),A[i].tolist()) for i in np.where(d>0)[0]])

a=Path('../../round1729/agreement/audit.py').read_text()
exec(a[a.index('def maximum'):a.index('def evaluate')])
result={}
for site,block in zip(['core','sensor'],records):
 base=block[:,:,2:10].reshape(len(block),-1,2,4)
 short=memory(block[:,:,:2],base[:,:,:,:2],144)
 for damp in [0,1130,4520]:
  terms=[base,short]
  if damp:
   z=memory(block[:,:,:2],base[:,:,:,:2],1/(1/damp-2j*np.pi/1130))
   terms.extend([z.real,z.imag])
  f=np.concatenate(terms,axis=3)
  r=fit(block,f)
  x=block[:,:,:2]+np.einsum('ijkl,kl->ijk',f,np.array(r['c']))
  r['forward']=bool(np.diff(x,axis=1).min()>0)
  r['ppm']=max(maximum(v,t)[0] for (p,q),t in zip(x.transpose(0,2,1),block[:,:,10]) for v in (p-t,q-t,p-q))
  tag=site+str(damp)
  result[tag]=r
  print(tag,r['lower'],r['upper'],r['forward'],r['ppm'],flush=True)
  Path('certificate.json').write_text(json.dumps(result))
