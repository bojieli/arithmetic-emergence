import sys,subprocess,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
h,dt=map(float,sys.argv[1:3]);D=int(sys.argv[3]);T=1080
L=int(1640/h)+5
pre=[]
for tag in [sys.argv[4]]:
 idx=data('tour')[0]
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(L)*h
 d=np.clip((96-r*c)/16,0,1)
 f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
 exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
 q=subprocess.check_output(['../../round943/center/rad',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes())
 x=np.frombuffer(q,'d').reshape(T+1,65,int(np.ceil(12/h))+1).transpose(0,2,1)[:,:,cl]
 w=x.reshape(T+1,-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 ph=np.angle(np.sum(w[:,0,None].conj()*w,axis=-1))
 amp=np.linalg.norm(w,axis=-1)
 np.savez_compressed(f'{tag}_{h}_{dt}.npz',phase=ph,amp=amp,neutral=x.mean(2),a=w[:,0])
t=np.arange(T+1)
exec('def mode'+Path('../../round843/response/run.py').read_text().split('def mode')[1].split('R=np.array')[0])
