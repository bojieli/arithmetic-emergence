from orient import *
# Supplement the j_y=1,k_z=±2 subspace by j_y=±1,k_z=0 at identical gap.
n=np.stack([np.exp(2j*np.pi*y*j/5).ravel()/np.sqrt(2) for j in [1,-1]],axis=0)
assert np.linalg.norm(M@n.T-mu*n.T)<1e-12
def energy(a):
    b=abs(a)**2;g=a**2
    return (b@K@b+g.conj()@L@g).real/125
def block(eta):
    a,b=np.array([1+eta,1-eta])/np.sqrt(2*(1+eta**2))
    c=U@(a*e[0]+b*e[5])
    l1=2*A*a*a+C*b*b;l2=2*B*b*b+C*a*a
    P=np.r_[U[:,[1,4,6,9]].T,n]
    P=np.r_[P,P*1j]
    def curvature(p):
        return (energy(c+p)+energy(c-p)-2*energy(c)-2*energy(p))
    h=np.array([[(curvature(p+r)-curvature(p-r))/4 for p in P] for r in P])
    lambdas=np.array([l1,l1,l2,l2,(l1+l2)/2,(l1+l2)/2])
    h-=np.diag(np.tile(2*lambdas,2))
    J=np.kron(np.array([[0.,1.],[-1.,0.]]),np.eye(6))
    f=J@h/(2*m)
    neutral=np.array([4,5,10,11])
    print('eta',eta,'neutral exponents',np.round(np.linalg.eigvals(f[np.ix_(neutral,neutral)]),5),'coupling',np.max(abs(f[neutral][:,[0,1,2,3,6,7,8,9]])))
    if eta==0:
        ev,u=np.linalg.eig(f)
        for s in [1,-1]:
            seed=np.r_[1,1,s,s,0,0]*.5
            seed=np.r_[seed,np.zeros(6)] if s==1 else np.r_[np.zeros(6),seed]
            z=np.linalg.solve(u,seed)
            print('seed',s,'exponents and seed overlaps',np.round(np.stack([ev,abs(z)]).T,5))
for eta in [0,.1,.5,1.]:block(eta)
