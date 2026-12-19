from pathlib import Path
import json,hashlib,numpy as np
def panels(y,c,s):
 return sum(v*y[i:i+60000:8] for i,v in enumerate(c))*s
def terms(z):
 return np.column_stack([z[:,0]+z[:,1],z[:,2]+z[:,3],z[:,4]])
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,2,7))
 q=a[:,:,2:]/a[:1,:,0,None]
 y=(q[:,1]-q[:,0])*np.minimum(1,(30000-.5*np.arange(len(a)))/1200)[:,None]
 u=terms(panels(y,[989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350))
 v=terms(panels(y,[7,32,12,32,14,32,12,32,7],1/45))
 assert u.shape==v.shape==(7500,3)
 dq=(a[:,:,:2]-a[:1,:,:2])/a[:1,:,0,None]
 q=dq[:,1]-dq[:,0]
 weight=np.minimum(1,(30000-.5*np.arange(len(a)))/1200)
 base=np.diff((q*weight[:,None])[::8],axis=0)
 def direct(c,s):
  x=base.copy()
  x[-300:]+=panels(q,c,s)[-300:]/1200
  return np.column_stack([x[:,1],x[:,0]-x[:,1]])
 def flux(z):return np.column_stack([z[:,0]+z[:,2],z[:,1]-z[:,2]])
 d=direct([989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350)
 e=direct([7,32,12,32,14,32,12,32,7],1/45)
 allseries=np.stack([u[:,:2],d,flux(u),e,flux(v)],axis=1)
 c=np.zeros((7501,5,2))
 c[1:]=allseries.cumsum(0)
 widths=set(range(100,1201,20))|set(range(240,361,4))
 vals={}
 for w in sorted(widths|{2*i for i in widths}):
  m=w//4
  x=np.concatenate([c[1:m],c[m:]-c[:-m],c[-1]-c[-m:-1]])
  assert len(x)==7500+m-1
  vals[w]=(np.sum(abs(x[:,:,0])+abs(x[:,:,1])-abs(x.sum(2)),axis=0)/m).tolist()
 return hashlib.sha256(a).hexdigest(),[c[-1].tolist(),[[w,vals[w],vals[2*w]] for w in sorted(widths)]]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
