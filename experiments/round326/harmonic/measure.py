from choose import *
import numpy as np
s=json.loads(Path('forecast.json').read_text())
tau=s['threshold']
T=np.array(s['filters'])
def classify(z):
 y=z[:,:,0];peak=abs(y).max(axis=1)
 active=(abs(y)>=peak[:,None]*.1)&(peak[:,None]>1.e-10)
 normal=z/np.where(active,y,1.)[:,:,None]
 q=np.stack([np.array([normal[:,j]@T[i].T for i in range(3)]) for j in range(3)])
 def dispatch(swap):
  m,k=(2,1) if swap else (1,2)
  err=np.stack([np.max(abs(q[1,0]-q[0,m]),axis=1),np.max(abs(q[2,0]-q[0,k]),axis=1)],axis=1)
  err=np.where(active[:,1:],err,0).max(axis=1)
  both=np.max(abs(q[1,k]-q[2,m]),axis=1)
  return err,both
 a,b=dispatch(False);c,d=dispatch(True)
 p=np.minimum(a,c);r=np.minimum(b,d)
 def decision(v,valid):
  return np.where(valid,np.where(v<=.9*tau,1,np.where(v>=1.1*tau,-1,0)),0)
 return active,p,decision(p,active[:,0]&active[:,1:].any(axis=1)),r,decision(r,active[:,1:].all(axis=1))
def evaluate(data,d,held):
 eta=.968+.008*np.log(84.79318771573914)
 e=np.where(np.isin(np.arange(257)*(d*5//8)%4,[1,2]),eta,1.)
 raw=data.reshape(-1,257,5)/e[None,:,None]
 samples={}
 for key in ['ideal','swapped','gain','order']+(['small','large'] if held else []):
  if key=='gain':x=raw*np.array([.43,.85,1.55,.93,.81])
  elif key=='order':x=raw[:,:,[0,2,1,3,4]]
  elif key in ['small','large']:
   u,seed=(.0001,326101) if key=='small' else (.001,326102)
   x=raw+np.random.default_rng(seed).uniform(-u,u,raw.shape)
  else:x=raw
  z=np.fft.fft(x,axis=-1)[:,:,:3].transpose(0,2,1)
  if key=='swapped':z=z[:,[0,2,1]]*np.array([1,.85j,-.7+.7j])[None,:,None]
  modes,p,decision,both,no=classify(z)
  items=[]
  for a in range(data.shape[1]):
   for h in range(data.shape[2]):
    ids=np.arange(len(tags))*data.shape[1]*data.shape[2]+a*data.shape[2]+h
    ref=tags.index(r['ref']);mask=ids!=ids[ref]
    def pack(v,m):
     u=v[ids];c=m[ids]
     return dict(target=int(c[ref]),value=float(u[ref]),fp=int(sum(c[mask]==1)),reject=int(sum(c[mask]==-1)),abstain=int(sum(c[mask]==0)),false=[tags[i] for i in np.flatnonzero(c==1) if i!=ref])
    items.append(dict(a=a,h=h,active=modes[ids[ref]].tolist(),main=pack(p,decision),without=pack(both,no)))
  samples[key]=items
 return samples
N=len(tags)
q=np.fromfile('micro.bin',dtype='<f8').reshape(N,2,5,257,5)
z=np.fromfile('legacy.bin',dtype='<f8').reshape(N,2,3,4,257,5)
out={'40':evaluate(q,40,True)}
for i,d in enumerate((24,48)):out[str(d)]=evaluate(z[:,i],d,False)
Path('scores.json').write_text(json.dumps(out,indent=1))
