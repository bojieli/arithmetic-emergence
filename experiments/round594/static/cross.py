import sys
from pathlib import Path
from weakchange import P
sys.path.insert(0,'../../round486/mixed')
import stationary as S,mixed
import numpy as np
from scipy.interpolate import CubicSpline
source=Path('../../round482/ybranch/finish.py').read_text().split("if __name__")[0].replace('if sign<0 and np.linalg.det(eff)<0:','if sign<0 and name.startswith("root"):').replace('Y=solve(op+2*g*kin+g*g*eye(L*d,format=\'csc\'))','g*=1 if np.linalg.det(eff)<0 else 1j\n            Y=solve(op+2*g*kin+g*g*eye(L*d,format="csc"))').replace('Y)/fact)','Y)/fact).real').replace('odd instability','odd |gamma|')
exec(source)
native=dense
dense=lambda k:P@native(k)@P.T if k%5==0 else native(k)
S.replace(1)
def run(X,r,w,N,name):
 X=mixed.solve(X,r,w,r[1]-r[0],N)
 assert X is not None
 np.savez_compressed(name,r=r,w=w,A=X)
 setup(name+'.npz',-1)
 return X
d=np.load('alt_mixed_1000_4.npz')
w=float(d['w']);X=d['A'];r=d['r']
for h,N,R in [(.5,4,400),(.5,3,250),(.5,5,250),(.25,4,250)]:
 t=np.arange(h/2,R,h)
 Y=CubicSpline(np.r_[-r[0],r],np.concatenate([X[:1],X]))(t)
 Y=np.pad(Y,[(0,0),(0,max(0,2*N+1-X.shape[1])),(0,0)])[:,:2*N+1]
 run(Y,t,w,N,f'root_{h}_{N}')
for omega in [.3935,.393,.3925,.392,.391,.390]:
 X=run(X,r,omega,4,f'scan_{omega}')
