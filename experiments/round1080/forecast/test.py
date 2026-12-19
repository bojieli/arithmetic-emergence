import sys,numpy as np
from pathlib import Path
width=int(sys.argv[5])
src=Path('../../round951/reunion/run.py').read_text().split('A,B,J=')[0].replace('str(T)]','str(T),str(width)]')
scale=int(sys.argv[6])
exec(src.replace('str(width)]','str(width),str(scale)]'))
nr=int(np.ceil(64/h))+1
A,B,J,K=z[:,:-66].reshape(T+1,4,65,nr).transpose(1,0,3,2)
unit=np.exp(4j*np.pi*np.arange(5)/5)/5
def mode(x):return x[...,cl].reshape(*x.shape[:-1],25,5)@unit
a,b=mode(A),mode(B)+mode(J)*r[:nr,None]**2+mode(K)*r[:nr,None]**4
Y=mode(z[:,-66:-1])
t=np.arange(T+1);r=r[:nr]
base=a[:,0]
ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
ref=ip(base,base)
ph=np.r_[0,np.cumsum(np.angle(ref))]
P=CubicSpline(r,np.sum(abs(a)**2,axis=-1),axis=1)
G=CubicSpline(r,2*r*r*np.sum((a.conj()*b).real,axis=-1),axis=1)
curv=(-a[:,2]+16*a[:,1]-15*a[:,0])/(6*h*h)
den0=1+A[:,0,cl].mean(-1)
scalar=z[:,-66:-1][:,cl].mean(-1)
slope=B[:,0,cl].mean(-1)+z[:,-1]
dcurv=((-A[:,2]+16*A[:,1]-15*A[:,0])[:,cl]).mean(-1)/(6*h*h)
from budget import predict
predict(scale,"checks/"+tag,width,h,dt,base,Y,b[:,0],curv,den0,scalar,slope,dcurv,np.array([(G.integrate(0,R)/(P.integrate(0,R)-R*P(R)))*(1-(R*P(R)/P.integrate(0,R))**6)for R in np.array([28,36,42])/c]))
