import numpy as np,sys,subprocess
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
tag=sys.argv[1];h,dt=map(float,sys.argv[2:4]);w=150;T=1150;L=int((T+240)/h)+5
idx=data('tour')[0]
_,U=profile(tag)
U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
r=np.arange(L)*h
d=np.clip((96-r*c)/16,0,1)
f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
q=subprocess.check_output(['./charge',str(L),str(h),str(dt),str(T),str(w)],input=idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
a=np.frombuffer(q,'d')
z=a[:-4-L].reshape(T,20+L)
q=np.vstack([np.hstack([z[:,:4],z[:,4+L:]]).reshape(-1,4),a[-4-L:-L]])
f=np.vstack([z[:,4:4+L],a[-L:]])
r=np.arange(L)*h
t=np.arange(T+1)
from scipy.integrate import simpson
W=[150,300,450,600]
imp=np.empty((len(W),T+1))
for j,w in enumerate(W):
 def step(x):
  u=np.clip((x-225)/w,0,1)
  return u**3*(10+u*(-15+6*u))
 for i in range(T+1):
  imp[j,i]=simpson(f[i]*r*.5*(step(i+r)-step(i-r)),x=r)
np.savez_compressed(f'charge{tag}_{h}_{dt}.npz',q=q,imp=imp)
