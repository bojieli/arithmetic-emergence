import sys,subprocess,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
h,dt=map(float,sys.argv[1:3]);D=int(sys.argv[3]);T=1120
L=int(1640/h)+5
code=int(sys.argv[4]);pre=[]
names=dict(w='weak',m='mixed',p='pure')
pair=sys.argv[5]
for tag in ['weak',names[pair[0]],names[pair[1]]]:
 idx=data('tour')[0]
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(L)*h
 d=np.clip((96-r*c)/16,0,1)
 f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
 exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
 pre.append(f.tobytes())
t=np.arange(T+1)
exec('def mode'+Path('../../round843/response/run.py').read_text().split('def mode')[1].split('R=np.array')[0])
records=[]
for j in range(2):
 q=subprocess.check_output(['./scatter',str(L),str(h),str(dt),str(T),str(D),str(code)],input=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()+pre[2]+pre[j])
 z=np.frombuffer(q,'d').reshape(T+1,-1)
 R,Z=z[:,:-3].reshape(T+1,2,65)[:,:,cl].transpose(1,0,2)
 C,U,V=z[:,-3:].T
 def phase(q):
  w=mode(q)
  return np.r_[0,np.cumsum(np.angle((w[:-1].conj()*w[1:]).sum(1)))]
 ref=phase(R);obs=phase(R+Z+(C+U+V)[:,None])
 records.append([CubicSpline(ref,t,extrapolate=False)(obs)-t,ref,obs,C,U,V])
np.savez_compressed(f'scalar{pair}_{code}_{D}_{h}_{dt}.npz',t=t,x=records)
