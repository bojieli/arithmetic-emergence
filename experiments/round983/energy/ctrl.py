import numpy as np,sys,subprocess
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
tag=sys.argv[1];h,dt=map(float,sys.argv[2:4]);w=int(sys.argv[4]);T=1150;name=sys.argv[5];start=825-w if name=="delay" else 225;L=int((T+240)/h)+5
idx=data('tour')[0]
_,U=profile(tag)
U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
r=np.arange(L)*h
d=np.clip((96-r*c)/16,0,1)
f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
q=subprocess.check_output(['./ctrl',str(L),str(h),str(dt),str(T),str(w),str(start)],input=idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
z=np.frombuffer(q,'d').reshape(256,-1,9)
assert np.isfinite(z).all()
np.savez_compressed(f'{name}{tag}_{w}.npz',w=w,h=h,dt=dt,z=z)
