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
def fit(block):
 y=block[:,:,:2]-block[:,:,10:]
 y=y-y[:,:1]
 f=block[:,:,2:10].reshape(len(y),-1,2,4)
 f=f-f[:,:1]
 scale=np.max(abs(f),axis=(0,1))
 f/=scale
 cuts=[];labels=[];c=np.zeros((2,4));bound=0
 for step in range(100):
  e=y+(f*c).sum(3)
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
  r=linprog(np.r_[np.zeros(8),1],A_ub=A[:,:-1],b_ub=A[:,-1],bounds=[(None,None)]*8+[(0,None)],options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  assert r.success,r.message
  bound=float(r.fun);c=r.x[:-1].reshape(2,4)
 else:raise AssertionError()
 d=-r.ineqlin.marginals
 assert d.min()>=-1e-9 and abs(d.sum()-1)<1e-8 and abs(d@A[:,-1]+bound)<1e-8 and abs(d@A[:,:8]).max()<1e-8
 return dict(lower=bound,upper=peak,c=(c/scale).tolist(),scale=scale.tolist(),support=[(labels[i],float(d[i]),A[i].tolist()) for i in np.where(d>0)[0]])
result={}
for site,block in zip(['core','sensor'],records):
 result[site]=fit(block)
 print(site,result[site]['lower'],result[site]['upper'],flush=True)
Path('certificate.json').write_text(json.dumps(result))
