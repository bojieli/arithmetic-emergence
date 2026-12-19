from launch import *
d=np.load('fine_0.394591845_4.npz')
r=d['r'];N=4;w=float(d['w'])
rr=np.arange(401);X=d['X']
U=coeff(N);X[:,:,0]-=1
A=CubicSpline(np.r_[-r[0],r],np.concatenate([X[:1],X]),axis=0)(rr.clip(max=r[-1]))
X=A@U.T
z=np.arange(5)*4*np.pi/5
out=[1+np.repeat(X[:,:,0,None].real,5,axis=2)]
for j in range(1,N+1):
 v=X[:,:,j,None]*np.exp(1j*j*z)
 if j>=2:v*=np.cos(.5*np.pi*np.clip((rr-200)/80,0,1))[:,None,None]**2
 out.extend([2*v.real,2*v.imag])
np.stack(out).reshape(9,401,25).transpose(0,2,1).copy().tofile('bg.bin')
