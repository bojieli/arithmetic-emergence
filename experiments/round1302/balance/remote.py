from pathlib import Path
import json,re,hashlib
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
neighbors=[vec(k) for k in ['nx','px','ny','py']]
def run(name):
 f=Path(name).with_suffix('.raw')
 a=np.memmap(f,dtype='<f8',mode='r',shape=(9601,5,384))
 h=float(name.split('_')[1]);rows=[]
 for i in [0,3]:
  x=a[:,i,9:].reshape(-1,3,125)
  c=x[:,1,:];q=(c-1)@proj
  z,phase=measure(q,velocity(q))
  lap=.95*((10+h)*(x[:,2]-c)+(10-h)*(x[:,0]-c))/(10*h*h)
  u=c*c-1
  force=c*(sum(u[:,j] for j in neighbors)-4*u)/16
  mean=-mass**2*(c.mean(axis=1,keepdims=True)**2-1)*q
  terms=np.stack([lap@proj,mean,force@proj+mass**2*q-mean],axis=-1)[8:-8]
  rate=-(terms/(mass*z)[:,:,None]).real
  integ=np.vstack([np.zeros((1,6)),np.cumsum((rate[1:]+rate[:-1]).reshape(-1,6)*.25,axis=0)])
  av=diff(integ).reshape(-1,2,3)
  if i==0: ref=diff(phase)[0];base=av[0]
  est=diff(phase)[2400:]/ref-1
  pair=(est[:,0]-est[:,1])*1e6
  d=(av[2400:]-base)/ref[:,None]
  comp=(d[:,0]-d[:,1])*1e6
  j=abs(pair).argmax()
  rows.append([i,1204+float(j)/2,float(pair[j]),*comp[j].tolist(),float(abs(pair-comp.sum(axis=1)).max())])
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({name:run(name) for name in names},allow_nan=False))
