import numpy as np,sys
L,S,r,j,cut=map(float,sys.argv[1:6]);j=int(j)
n=int(L*cut/(2*np.pi*S))
k=np.arange(-n,n+1);x,y,z=np.array(np.meshgrid(k,k,k,indexing='ij')).reshape(3,-1)
mask=x*x+y*y+z*z<=(cut*L/(2*np.pi*S))**2
m=np.stack([x[mask],y[mask],z[mask]],1)
p=m*2*np.pi/L
assert 2*cut/S<np.pi/5 or 4*cut/S<2*np.pi/5+1e-14
def D(t):return .12*np.exp(-4j*t)+.96*np.exp(1j*t)-.08*np.exp(6j*t)
def T(t):return (2-2*np.cos(5*t))/25
def matrix(p):
 x,y,z=p.T
 U=np.roll(np.eye(5),1,axis=1);E=np.exp(2j*np.pi*r*np.arange(5)/5)
 X=D(x)[:,None,None]*U
 diag=6+T(x)+T(y)+T(z)-2*D(z).real
 return (diag[:,None]-2*(D(y)[:,None]*E).real)[:,:,None]*np.eye(5)-X-X.conj().transpose(0,2,1)
a,V=np.linalg.eigh(matrix(p));b=np.sqrt(a[:,j]);Z=V[:,:,j]
_,R=np.linalg.eigh(matrix(np.zeros((1,3))))
ov=Z.conj()@R[0,:,j]
Z*= (ov/abs(ov))[:,None]
A=np.exp(-np.sum(p*p,axis=1)*S*S/2)
A/=np.linalg.norm(A)
print(len(m),b.min(),b.max(),abs(ov).min(),np.max(abs(matrix(p)@Z[:,:,None]-a[:,j,None,None]*Z[:,:,None])))
assert abs(ov).min()>.5
np.column_stack([m,b,A,Z.real,Z.imag]).astype('d').tofile(sys.argv[6])
