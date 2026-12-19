from pathlib import Path
import numpy as np,sys,subprocess
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
h,dt=map(float,sys.argv[1:3])
tag=sys.argv[3]
L=int(1400/h)+5;T=1080
r=np.arange(L)*h
idx=data('uniform')[0]
_,U=profile(tag)
U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
t=np.clip((96-r*c)/16,0,1)
f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(t**3*(10+t*(-15+6*t)))
out=subprocess.check_output(['./emit',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes())
np.save(f'{tag}_{h}_{dt}',np.frombuffer(out,'d').reshape(T+1,L))
