from scipy.interpolate import CubicSpline
import numpy as np,sys
d=np.load(sys.argv[1]);h=float(sys.argv[2])
p=int(d['p']);X=d['X'];w=d['w'];N=X.shape[-1]//2
r=np.arange(round(240/h)+2)*h
x=np.minimum(d['r'][-1],r)
Y=CubicSpline(d['r'],X,axis=0)(x)
Y[:,:,0]-=1
theta=4*np.pi*np.arange(p)/p
tail=Y[-1,:,0].mean()
Y[r>=d['r'][-1],:,0]=tail*d['r'][-1]/r[r>=d['r'][-1],None]
q=np.broadcast_to(Y[:,:,0,None],(len(r),p,p)).copy()
v=q*0
for n in range(1,N+1):
    W=Y[:,:,1] if n==1 else Y[:,:,2*n-2]+1j*Y[:,:,2*n-1]
    val=np.sqrt(2)*W[:,:,None]*np.exp(1j*theta*n)
    if n>1:val*=np.cos(np.clip((r-105)/40,0,1)*np.pi/2)[:,None,None]**2
    q+=val.real;v+=w*n*val.imag
with open(sys.argv[3],'wb') as f:
    np.array([d['m']]).tofile(f);q.tofile(f);v.tofile(f)
