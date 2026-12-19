from analyze import *
import subprocess as sp
T=5
h=.04
dt=.02
# Independent numpy leapfrog in a small random box, ±16 stencil touches exact causal boundary.
n=1101;m=n//2
rng=np.random.default_rng(996)
a=np.load('../../round969/walk/walk.npz')
B=a['T'][a['v'][32000:32000+n]]
ids=a['ids'];X,V=rng.normal(size=(2,n,125))*.004
data=np.int32(m).tobytes()+ids.tobytes()+X.T.tobytes()+(dt*V).T.tobytes()+B.T.tobytes()
s=np.r_[q*25,-1,1]+m
for linear in (0,1):
 rec=np.frombuffer(sp.run(['./solve','25',str(T),str(linear),'4'],input=data,capture_output=True,check=True).stdout).reshape(T+1,13,125)
 y=X.copy();prev=0.
 peak=0
 for k in range(T*50+1):
    if k%50==0:peak=max(peak,np.max(abs(rec[k//50]-y[s])))
    z=y*(2 if linear else 2+y)
    f=(1 if linear else 1+y)*(4*z-sum(z[:,p] for p in ids[:,1:].T))/16
    accel=np.diff(B[:-1]*np.diff(y,axis=0),axis=0)/h**2-f[1:-1]
    nxt=y.copy()
    if k==0:nxt[1:-1]+=dt*V[1:-1]+.5*dt*dt*accel
    else:nxt[1:-1]=2*y[1:-1]-prev[1:-1]+dt*dt*accel
    prev,y=y,nxt
 print(linear,'max error',peak)
 assert peak<1e-12
