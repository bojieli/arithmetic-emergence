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
f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
q=subprocess.check_output(['../../round951/reunion/wave1',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes())
nr=int(np.ceil(64/h))+1
z=np.frombuffer(q,'d').reshape(T+1,-1)
A,B=z[:,:-65].reshape(T+1,2,65,nr).transpose(1,0,3,2)
unit=np.exp(4j*np.pi*np.arange(5)/5)/5
def mode(x):return x[...,cl].reshape(*x.shape[:-1],25,5)@unit
a,b=mode(A),mode(B)
Y=mode(z[:,-65:])
t=np.arange(T+1);r=r[:nr]
base=a[:,0]
ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
ref=ip(base,base)
ph=np.r_[0,np.cumsum(np.angle(ref))]
def age(Y):
 dp=np.r_[0,np.cumsum(np.imag((ip(base,Y)+ip(Y,base))/ref))]
 return dp*CubicSpline(ph,t)(ph,1)
sys.path.insert(0,'../../round943/center')
from demod import demod
P=CubicSpline(r,r**2*np.sum(abs(a)**2,axis=-1),axis=1)
G=CubicSpline(r,2*r**4*np.sum((a.conj()*b).real,axis=-1)/3,axis=1)
J=CubicSpline(r,r**3*np.sum(abs(a)**2,axis=-1)/3,axis=1)
def taper(F,l,u):
 H=F.antiderivative()
 return H.integrate(l,u)/(u-l)-H(0.)
v=[]
for R,w in [(36,2),(28,2),(42,2),(36,4)]:
 l,u=(R-w/2)/c,(R+w/2)/c
 m=taper(P,l,u)
 d=taper(G,l,u)/m
 e=J.integrate(l,u)/(u-l)/m
 y=d*(1-e**6)/(1-e)
 i=t[800:961]
 z=demod(y[:961],ph[:961])[0]*.008
 v.append([z[450],z[960],np.polyfit(i,z[i],1)[0]])
 print(tag,R,w,v[-1])
np.savetxt(tag+'.txt',v)
