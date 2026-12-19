import numpy as np,sys,subprocess
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
idx,_,_=data('tour')
h,dt=map(float,sys.argv[1:3])
dist=np.array(list(map(int,sys.argv[3:])))
T=1080
L=int(1640/h)+5
pre=[idx.astype('i').tobytes()]
import os
k=os.environ['PAIR']
tags=dict(w='weak',m='mixed',p='pure')
for tag in ['weak',tags[k[0]],tags[k[1]]]:
 _,U=profile(tag)
 U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
 r=np.arange(L)*h
 t=np.clip((96-r*c)/16,0,1)
 f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(t**3*(10+t*(-15+6*t)))
 pre.append(f.tobytes())
q=subprocess.check_output(['./wave',str(L),str(h),str(dt),str(T),str(len(dist)),*sys.argv[3:]],input=b''.join(pre))
n=len(dist)*2
z=np.frombuffer(q,'d').reshape(T+1,-1)
B=z[:,:n*L//2].reshape(T+1,-1,L)
Z=z[:,n*L//2:].reshape(T+1,2+4*n,125)
A=Z[:,:2]
Y=Z[:,2:2+2*n]+Z[:,2+2*n:]
t=np.arange(T+1)
def mode(x):
 return x.reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
def age(a,b,y):
 a,b,y=map(mode,[a,b,y])
 ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
 def phase(w):return np.r_[0,np.cumsum(np.angle(ip(w,w)))]
 ref=CubicSpline(phase(a),t)
 ph=phase(b)
 dp=np.r_[0,np.cumsum(np.imag((ip(b,y)+ip(y,b))/ip(b,b)))]
 return np.stack([ref(ph)-t,dp*ref(ph,1)])
R=np.array([age(A[:,i//n],A[:,i//n]+Y[:,i],Y[:,i+1]) for i in range(0,2*n,2)]).reshape(2,len(dist),2,-1)
assert np.isfinite(R).all()
np.savez(k+f'_{h}_{dt}.npz',D=dist,R=R)
