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
 def spectrum(z):
  n=16384
  f=np.fft.rfftfreq(n,d=4.)
  band=(f>=1/720)&(f<=1/480)
  factor=np.full(len(f),2/n);factor[[0,-1]]=1/n
  spec=np.fft.rfft(z[:,:2],n=n,axis=0)
  q={};errors=[];r=dict(net=float(z[:,:2].sum()))
  for size in (75,150,300):
   width=size*4
   c=np.cumsum(np.pad(z[:,:2],((size,size-1),(0,0))),axis=0)
   avg=(c[size:]-c[:-size])/size
   assert len(avg)==len(z)+size-1
   H=abs(np.fft.rfft(np.ones(size)/size,n=n))**2
   power=factor*H*abs(spec.sum(axis=1))**2
   auto=float(np.sum(factor*H*np.sum(abs(spec)**2,axis=1)))
   cross=float(2*np.sum(factor*H*(spec[:,0]*spec[:,1].conj()).real))
   errors.extend([abs(power.sum()-np.sum(avg.sum(1)**2))/power.sum(),abs(auto+cross-power.sum())/power.sum(),abs(auto-np.sum(avg**2))/auto])
   q[width]=power
   r['cross'+str(width)]=cross/auto
   r['norm'+str(width)]=float(power.sum())
  r['fraction300']=float(q[300][band].sum()/q[300].sum())
  for width in [600,1200]:
   loss=q[300]-q[width]
   assert loss.min()>-1e-12*q[300].max() and loss.sum()>0
   r['fraction'+str(width)]=float(loss[band].sum()/loss.sum())
   r['period'+str(width)]=float(1/f[np.argmax(loss[1:])+1])
  r['closure']=float(max(errors))
  assert r['closure']<1e-9
  return r
 return hashlib.sha256(a).hexdigest(),[spectrum(u),spectrum(v)]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
