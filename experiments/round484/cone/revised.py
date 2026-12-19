from symmetry import *
V,M=graph()
N=len(M)
T,P=perm(V)
dz=V[:,2,None]-V[:,2]
same=(V[:,0,None]==V[:,0])&(V[:,1,None]==V[:,1])&(V[:,3,None]==V[:,3])
Ps=[same*np.cos(2*np.pi*k*dz/5)*(1+(k!=0))/5 for k in range(3)]
def U(theta):
    return same*(1+sum(2*np.cos(k*(2*np.pi*dz/5+theta)) for k in [1,2]))/5
def orig(x):return (x*x)@M@(x*x)/8
F=np.eye(N)-2*Ps[1]
def rev(x):return (orig(x)+orig(F@x))/2
rng=np.random.default_rng(484)
x=rng.normal(size=N)
A=U(.364)
B=sum(w*p for w,p in zip([1.,.81,1.21],Ps))
print('U and projector controls',abs(sum(Ps)-np.eye(N)).max(),abs(A.T@A-np.eye(N)).max(),abs(U(np.pi)-F).max())
print('Hessian shift',abs((M+F@M@F)/2-M).max())
for name,y in [('identity',x),('one sign',x*np.where(np.arange(N)==0,-1,1)),('block',x*np.where(same[0],-1,1)),('U',A@x)]+[('perm%d'%i,x[g]) for i,g in enumerate(T+P)]:
    print(name, 'orig Δ %.7g rev Δ %.7g kinetic Δ %.7g'%(orig(y)-orig(x),rev(y)-rev(x),y@B@y-x@B@x))
l=(5-np.sqrt(5))/16
print('class, dimension, eig multiplicity at μ, c, normalized phase at v=.5')
for k,(p,c) in enumerate(zip(Ps,[1,.9,1.1])):
    # analytic real Fourier basis
    basis=[]
    for j in np.where(V[:,2]==0)[0]:
        basis.append(same[j]*np.cos(2*np.pi*V[:,2]*k/5))
        if k:basis.append(same[j]*np.sin(2*np.pi*V[:,2]*k/5))
    W=np.stack(basis,axis=1)
    W/=np.linalg.norm(W,axis=0)
    assert np.max(abs(W@W.T-p))<1e-10
    assert np.max(abs(B@W-c*c*W))<1e-10
    z=np.linalg.eigvalsh(W.T@M@W)
    print(k,len(z),sum(abs(z-l)<1e-9),c,np.sqrt(1-.25/c**2))
