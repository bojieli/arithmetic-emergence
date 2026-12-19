import numpy as np,os
from pathlib import Path
def measure(p,index,f):
 rng=np.random.default_rng([1092,index,1])
 a=np.load(p.name);z=a['z'];W=a['W'].transpose(0,2,1);h=z[1]-z[0]
 b=np.load(p)['data'][0,0,:881]
 y=h*np.arange(-3,4);H=np.linalg.pinv(np.c_[y**2,y,np.ones_like(y)])
 levels=np.array([0.,1e-7,1e-6,1e-5,1e-4])
 repeats=32;s=np.repeat(levels,repeats);n=len(s)
 def sample(t,pos):
  q=np.rint(pos/h).astype(int)+len(z)//2
  j=q[:,None]+np.arange(-3,4)[None,:]
  eta=rng.normal(size=(repeats,7,25,2)).view(complex).reshape(repeats,7,25)
  u=W[t,j]+np.tile(eta,(len(levels),1,1))*s[:,None,None]
  return q,u
 x=np.zeros((901,n));v=np.zeros(n)
 for t in range(5,900):
  q,u=sample(t-5,x[t])
  y=np.sum(abs(u)**2,axis=2)
  a1,b1,c1=H@np.log(y).T
  e=np.where(a1<0,np.clip(z[q]-.5*b1/a1-x[t-5],-4,4),0.)
  v=np.clip(v+.007*e,-.75,.75)
  x[t+1]=x[t]+np.clip(v+.15*e,-.75,.75)
 assert np.max(abs(np.diff(x,axis=0)))<=.750000001
 angle=np.zeros((881,n));amp=np.zeros_like(angle);coh=np.ones_like(amp)
 for t in range(881):
  pos=x[t];q,u=sample(t,pos)
  y=(pos-z[q])/h;w=0.
  for i in range(-3,4):
   g=np.prod([(y-j)/(i-j) for j in range(-3,4) if i!=j],axis=0)
   w+=u[:,i+3]*g[:,None]
  amp[t]=np.linalg.norm(w,axis=1);w/=amp[t,:,None]
  if t:
   corr=np.sum(w*old.conj(),axis=1)
   coh[t]=abs(corr)
   angle[t]=angle[t-1]+np.angle(corr)
  old=w
 d0=np.load('stable/'+p.name)['track']
 for val,y in zip([x[:881],amp,angle,coh],d0):
  assert np.max(abs(val[:,0]-y))<1e-6
 def slope(y):
  t=np.arange(681)-340
  return (t@y[200:881])/(t@t)
 y=np.stack([slope(x),slope(angle),np.min(amp[200:],axis=0)/amp[0],np.min(coh[200:],axis=0),np.max(abs(x[200:881]-b[200:,None]),axis=0)],axis=1).reshape(len(levels),repeats,5)
 assert np.isfinite(y).all()
 np.savez_compressed(str(f)+'.tmp',y=y,s=levels)
 os.replace(str(f)+'.tmp.npz',f)
out=Path('noise');out.mkdir(exist_ok=True)
inputs=sorted(Path('compact').glob('*_900_1.25_0.05.npz'));assert len(inputs)==30
for i,p in enumerate(inputs):
 f=out/p.name
 if not f.exists():measure(p,i,f)
 print(p.name,flush=True)
