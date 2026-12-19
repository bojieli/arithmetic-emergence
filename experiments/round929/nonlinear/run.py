import sys,subprocess,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
h,dt=map(float,sys.argv[1:3]);D=int(sys.argv[3]);T=1080
L=int(1640/h)+5
code=int(sys.argv[4]);pre=[]
for tag in ['weak','mixed']:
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
 q=subprocess.check_output(['./finite',str(L),str(h),str(dt),str(T),str(D),str(code),*sys.argv[5:9]],input=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()+pre[0]+pre[j])
 z=np.frombuffer(q,'d').reshape(T+1,-1)
 R,Z,S,Y,B,C=z.reshape(T+1,6,65)[:,:,cl].transpose(1,0,2)

 records.append([age(R,Z+C),cumulative_trapezoid(C.mean(1),t,initial=0),age(S,Y+float(sys.argv[8])*B),B.mean(1),C.mean(1)])
np.savez_compressed(f'finite{sys.argv[8]}_{sys.argv[7]}_{code}_{sys.argv[5]}_{D}_{h}_{dt}.npz',t=t,x=records)
