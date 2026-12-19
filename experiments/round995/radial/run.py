from pathlib import Path
import sys
exec(Path('../../round983/energy/charge.py').read_text().split('q=subprocess')[0].replace('T=1150','T=1600'))
name=sys.argv[4]
if name=='trim':
 a=np.clip((64-r*c)/16,0,1)
 f*=a**3*(10+a*(-15+6*a))
if name=='phase':
 # time reverse only
 f[1]*=-1
q=subprocess.check_output(['./solve',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
z=np.frombuffer(q,'d').reshape(-1,4,15,8)
assert np.isfinite(z).all() and len(z)==4000
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
X=f[:,cl]
F,T=X
Fr=CubicSpline(r[:int(200/h)],F[:,:int(200/h)],axis=-1)(r[:int(200/h)],1)
a=F*(2+F)
M=(4*a-a[data('tour')[0][:,1:]].sum(axis=1))/8
e=(.5*T**2+a*M/8).mean(0)
e[:Fr.shape[1]]+=.5*np.mean(Fr**2,0)
E=simpson(e*r*r,x=r)
np.savez_compressed(f'{name}_{tag}_{h}_{dt}.npz',E=E,z=z[:,:,:,:4],en=z[:,0,:,4:])
