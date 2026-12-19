from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
v=.5337;c=.712768189823743;rho=np.sqrt(1-(v/c)**2)
t=np.arange(81)*1.024
def read(p):
 m,k,tag,h=p.stem.split('_')
 a=np.fromfile(p).reshape(81,1000,3)
 assert np.isfinite(a).all()
 u=np.fromfile(f'{k}_{tag}.bin').reshape(2,4000,125)[0,::4]
 basis=np.fromfile(f'{m}_{k}.bin',offset=2504,count=250)
 z=u@(basis[:125]-1j*basis[125:])*2/125
 assert np.max(abs(a[0]-np.stack([z.real,z.imag,u.mean(1)],1)))<1e-12
 if tag=='boost':
  kernel=np.exp(2j*np.pi*np.outer(500+t*v/.32,np.fft.fftfreq(1000)))
  y=np.einsum('ij,ijq->iq',kernel,np.fft.fft(a,axis=1)).real/1000
 else:y=a[:,500]
 z=y[:,0]+1j*y[:,1]
 return np.array([np.unwrap(np.angle(z)),abs(z),y[:,2]]).T
print('target',rho)
for k in [1,2]:
 ref=np.loadtxt(f'../../round740/covariant/ref_{k}.txt')[::32]
 for h in ['.016','.008','.004','.002']:
  pair=[]
  for m in [2,0]:
   paths=[Path(f'{m}_{k}_{tag}_{h}.dat') for tag in ('rest','boost')]
   if not all(p.exists() and p.stat().st_size==1944000 for p in paths):continue
   r,b=map(read,paths)
   age=make_interp_spline(t,r,k=9)(rho*t)
   pair.append(np.stack([r,b]))
   def rates(i,j):
    p=b[j,0]-b[i,0]
    return (rho*p/(age[j,0]-age[i,0]),p/(r[j,0]-r[i,0]),rho*p/(ref[j,5]-ref[i,5]))
   print('k h m',k,h,m,'matched lab dense',*rates(16,64),*rates(0,80),'max phase amp scalar',*abs(b-age).max(axis=0))
  if len(pair)==2:print('control',k,h,*abs(pair[0]-pair[1]).max(axis=(0,1)))
