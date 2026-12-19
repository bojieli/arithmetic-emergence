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
 def measure(z,d):
  n=int(65536/d)
  f=np.fft.rfftfreq(n,d=d)
  base=abs(np.fft.rfft(z,n=n))**2*(2/n)
  base[[0,-1]]*=.5
  powers=[];r={};errors=[]
  for w in (300,600,1200):
   m=int(w/d)
   p=base*abs(np.fft.rfft(np.ones(m)/m,n=n))**2
   c=np.cumsum(np.pad(z,(m,m-1)))
   errors.append(abs(p.sum()-np.sum(((c[m:]-c[:-m])/m)**2))/p.sum())
   r['norm'+str(w)]=float(p.sum())
   powers.append(p)
  loss=powers[0]-powers[1]
  gain=np.cos(np.pi*300*f)**2
  errors.append(abs(powers[1]-powers[0]*gain).sum()/powers[1].sum())
  assert max(errors)<1e-9 and loss.sum()>0 and loss.min()>-1e-12*loss.max()
  k=1+np.argmax(loss[1:])
  r.update(peak=float(1/f[k]),gain=float(gain[k]),closure=float(max(errors)))
  for label,lo,hi in [('short',17.5,18.8),('middle',110,130),('long',480,720)]:
   r[label]=float(loss[(f>=1/hi)&(f<=1/lo)].sum()/loss.sum())
  r['fast']=float(loss[f>1/8].sum()/loss.sum())
  return r
 z=y[:,:4].sum(axis=1)
 return hashlib.sha256(a).hexdigest(),[measure((z[1:]+z[:-1])*.25,.5),measure(u[:,:2].sum(axis=1),4)]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
