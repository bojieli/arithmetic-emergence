from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
v=.5337;c=.712768189823743;rho=np.sqrt(1-(v/c)**2)
t=np.arange(81)*1.024
def read(p):
 m,k,*parts,h=p.stem.split('_');tag='_'.join(parts).replace('_fine','')
 a=np.fromfile(p).reshape(81,1000,3)
 assert np.isfinite(a).all()
 u=np.fromfile(f'{k}_{tag}.bin').reshape(2,4000,125)[0,::4]
 basis=np.fromfile(f'{m}_{k}.bin',offset=2504,count=250)
 z=u@(basis[:125]-1j*basis[125:])*2/125
 assert np.max(abs(a[0]-np.stack([z.real,z.imag,u.mean(1)],1)))<1e-12
 if 'boost' in tag:
  kernel=np.exp(2j*np.pi*np.outer(500+t*v/.32,np.fft.fftfreq(1000)))
  y=np.einsum('ij,ijq->iq',kernel,np.fft.fft(a,axis=1)).real/1000
 else:y=a[:,500]
 z=y[:,0]+1j*y[:,1]
 return np.array([np.unwrap(np.angle(z)),abs(z),y[:,2]]).T
for k in (1,2):
 for speed in ('32','58'):
  v=int(speed)/100
  rates=[]
  for h,tag in [('.004',''),('.004','_fine'),('.002','')]:
   rpath=Path(f'0_{k}_rest{tag}_{h}.dat')
   if not tag:rpath=Path('../../round743/ages')/rpath
   bpath=Path(f'0_{k}_{speed}_boost{tag}_{h}.dat')
   if not bpath.exists():continue
   r,b=map(read,[rpath,bpath])
   assert np.all(np.diff(r[:,0])>0) and np.all(np.diff(b[:,0])>0)
   assert b[:,0].max()<r[-1,0]
   inv=make_interp_spline(r[:,0],t,k=5)(b[:,0])
   slopes=np.array([(inv[j]-inv[i])/(t[j]-t[i]) for i,j in [(16,64),(0,80)]])
   rates.append(slopes)
   rho=np.sqrt(1-(v/c)**2)
   print(k,v,h,tag,'slopes',slopes,'target',rho,'errors',slopes-rho,'max age error',abs(inv-rho*t).max())
  if len(rates)==3:print('time step change',rates[1]-rates[0],'pass',np.max(abs(rates[1]-rates[0]))<.0005 and np.max(abs(np.array(rates)-rho))<.0015)
