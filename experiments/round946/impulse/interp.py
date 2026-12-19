import numpy as np,sys,subprocess
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
tag=sys.argv[1];h,dt=map(float,sys.argv[2:4]);T=int(sys.argv[4]);L=int((T+240)/h)+5
idx=data('tour')[0]
_,U=profile(tag)
U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
r=np.arange(L)*h
d=np.clip((96-r*c)/16,0,1)
f=CubicSpline(np.arange(U.shape[-1])*.02,U,axis=-1)(np.minimum(r,400))*(d**3*(10+d*(-15+6*d)))
exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
q=subprocess.check_output(['./higher',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes())
nr=int(np.ceil(64/h))+1
z=np.frombuffer(q,'d').reshape(T+1,-1)
A,B,J=z[:,:-65].reshape(T+1,3,65,nr).transpose(1,0,3,2)
unit=np.exp(4j*np.pi*np.arange(5)/5)/5
def mode(x):return x[...,cl].reshape(*x.shape[:-1],25,5)@unit
a,b=mode(A),mode(B)+mode(J)*r[:nr,None]**2
Y=mode(z[:,-65:])
t=np.arange(T+1);r=r[:nr]
base=a[:,0]
ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
ref=ip(base,base)
ph=np.r_[0,np.cumsum(np.angle(ref))]
def age(Y):
 dp=np.r_[0,np.cumsum(np.imag((ip(base,Y)+ip(Y,base))/ref))]
 return dp*CubicSpline(ph,t)(ph,1)
P=CubicSpline(r,np.sum(abs(a)**2,axis=-1),axis=1)
G=CubicSpline(r,2*r*r*np.sum((a.conj()*b).real,axis=-1),axis=1)
curv=(-a[:,2]+16*a[:,1]-15*a[:,0])/(6*h*h)
data=[]
for R in np.array([28,36,42])/c:
 den=P.integrate(0,R)
 edge=R*P(R)/den
 x=G.integrate(0,R)/(den-R*P(R))
 for m in [6,0]:
  y=x*(1-edge**m) if m else x
  data.append(np.stack([y,edge,age(Y),age(y[:,None]*b[:,0]),age(.5*y[:,None]**2*curv)]))
np.savez_compressed(f'interp/{tag}_{h}_{dt}_{T}.npz',phase=ph,x=data)
