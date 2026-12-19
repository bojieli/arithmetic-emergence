import sys,subprocess,numpy as np
sys.path.insert(0,'../../round908/dipole')
from predict import predict,slopes,c
sys.path.insert(0,'../../round791/uniform')
from init import profile,data
from scipy.interpolate import CubicSpline
D=int(sys.argv[1]);h=float(sys.argv[2]);dt=float(sys.argv[3]);q=sys.argv[4]
T=1080;L=int(1250/h)+5
r=h*np.arange(L)
def gradient(tag):
 y=np.load(f'../../round908/dipole/{tag}_1.0_0.125.npy')
 i=int(D/c)
 return CubicSpline(np.arange(i-3,i+5),y[:,i-3:i+5],axis=1)(D/c,1)
g=gradient(q)-gradient('weak')
# Terms at the origin multiply the dipole coordinate, hence do not contribute directly.
G=CubicSpline(np.arange(-1500,2621),np.pad(g,(1500,1800),mode='edge'))
A=G.antiderivative(2);I=A.antiderivative()
t=np.arange(round((T+2*L*h)/dt)+1)*dt-L*h
idx=data('uniform')[0];_,u=profile('weak')
u=u.reshape(2,125,-1);u-=u.mean(1,keepdims=True)
s=np.clip((96-r*c)/16,0,1)
f=u[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(s**3*(10+s*(-15+6*s)))
inp=idx.astype('i').tobytes()+f.tobytes()+A(t).tobytes()+I(t).tobytes()
z=np.frombuffer(subprocess.check_output(['./scatter',str(L),str(h),str(dt),str(T),str(D)],input=inp),'d')*1e6
assert len(z)==1081 and np.isfinite(z).all()
p=np.loadtxt(f'../../round908/dipole/{q}{D}.txt')[:,-1]
np.savetxt(f'{q}{D}_{h}_{dt}.txt',np.c_[np.arange(1081),z,p])
print(q,D,h,dt,slopes(np.stack([z,p]),D),flush=True)
