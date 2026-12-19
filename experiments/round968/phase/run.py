import sys,subprocess,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
sys.path.insert(0,'../../round937/accelerations')
from calc import run
names=dict(w='weak',m='mixed',p='pure')
h,dt=map(float,sys.argv[1:3]);D=int(sys.argv[3]);T=1072
pair=sys.argv[4];gate=int(sys.argv[5]);mono=len(sys.argv)>6 and sys.argv[6]=='mono';clean=False;sample=int(gate==80 and not mono and not clean);prefix=('cm' if mono else 'cd') if clean else ('mono' if mono else '')
L=int(1580/h)+5
pre=[]
for tag in map(names.get,pair[::-1]):
 idx=data('tour')[0]
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(L)*h
 d=np.clip((96-r*c)/16,0,1)
 f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
 exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
 if not pre:f=np.roll(f.reshape(2,13,5,L),int(sys.argv[6]),axis=2).reshape(2,65,L)
 pre.append(f.tobytes())
t=np.arange(T+1)
exec('def mode'+Path('../../round843/response/run.py').read_text().split('def mode')[1].split('R=np.array')[0])
t0,_,x,_,_=run(D,*map(names.get,pair))
X=CubicSpline(t0,x[0])(np.arange(round(T/dt)+1)*dt)
q=subprocess.check_output(['../../round960/doppler/multipole',*map(str,[L,h,dt,T,D,gate,sample])],input=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()+pre[0]+pre[1]+X.tobytes())
if mono:
 R,Z,S,Y,C,E=np.frombuffer(q,'d').reshape(T+1,6,65)[:,:,cl].transpose(1,0,2)
 np.savez_compressed(f'{sys.argv[6]}_{pair}{D}_{gate}_{h}_{dt}.npz',x=[age(R,Z+C),age(S,Y)],maxima=[abs(X).max(),abs(C).max()])
 sys.exit()
R,Z,U,C,E=np.frombuffer(q,'d').reshape(T+1,5,65)[:,:,cl].transpose(1,0,2)
np.savez_compressed(f'{sys.argv[6]}_{pair}{D}_{gate}_{h}_{dt}.npz',x=[age(R,Z+C),age(R,U+E)],maxima=[abs(X).max(),abs(C).max(),abs(E).max()])
