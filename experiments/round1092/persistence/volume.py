from pathlib import Path
import numpy as np,os
def volume(p,f):
 d=np.load(p);x=d['data'][0,0];center=d['energy']
 v=np.polyfit(np.arange(200,901),x[200:],1)[0]
 gamma=1/np.sqrt(1-v*v)
 h=float(p.stem.split('_')[-2])
 e=np.load(p.with_suffix('.energy.npy').name,mmap_mode='r')
 n,m,L=e.shape
 z=h*(np.arange(L)-L//2)
 r=h*np.arange(m)[:,None]
 out=[]
 for dens,c in zip(e,center):
  keep=np.where(abs(z-c)<=60)[0]
  q=z[keep]-c
  local=dens[:,keep]
  def read(R,g):
   s=np.maximum(0,np.minimum((r+h/2)**2,R**2-(g*q)**2)-np.maximum(0,r-h/2)**2)
   y=np.pi*h*local*s
   mean=np.sum(y*q)/np.sum(y)
   ax=np.sqrt(np.sum(y*(q-mean)**2)/np.sum(y))
   perp=np.sqrt(.25*np.sum(y*(s+2*np.maximum(0,r-h/2)**2))/np.sum(y))
   return [np.sum(y),mean,ax,perp]
  out.append([[read(R,g) for R in [24,36,60]] for g in [1,gamma]])
 result=np.array(out)
 assert np.allclose(result[:,0,:,0].T,d['en'],rtol=1e-10,atol=1e-12)
 np.savez_compressed(str(f)+'.tmp',y=result,gamma=gamma)
 os.replace(str(f)+'.tmp.npz',f)
out=Path('volume');out.mkdir(exist_ok=True)
for p in sorted(Path('compact').glob('*_900_*.npz')):
 if not (out/p.name).exists():volume(p,out/p.name)
