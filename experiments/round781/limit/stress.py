from scipy.linalg import block_diag,eigvalsh
import numpy as np
rng=np.random.default_rng(781)
def mat(shape):
    b=rng.lognormal(0,1.8,shape+(3,))
    n=b.size//3
    D=np.stack([np.roll(np.eye(n).reshape(*shape,n),-1,i).reshape(n,n)-np.eye(n) for i in range(3)],axis=1)
    v=np.tile(np.eye(3),(n,1))
    d=D.reshape(-1,n)
    return d.T@(b.reshape(-1,1)*d),d.T@(b.reshape(-1,1)*v),v.T@(b.reshape(-1,1)*v)
def stress():
    shape=(2,2,3)
    n=np.prod(shape)
    m=4
    H,g,U=zip(*(mat(shape) for _ in range(m)))
    B=sum(U)-sum(g).T@np.linalg.pinv(sum(H))@sum(g)
    q=np.diff(np.eye(n),axis=0).T
    R=np.kron(np.eye(m),q)
    H=R.T@block_diag(*H)@R
    g=R.T@np.vstack(g)
    U=sum(U)
    M=np.diff(np.eye(m),axis=0)
    M=M.T@np.diag(rng.lognormal(size=m-1))@M
    J=np.kron(M,q.T@q)
    A=U-g.T@np.linalg.solve(H,g)
    E=B-A
    for t in np.logspace(-5,5,21):
        x=np.linalg.solve(H+t*J,g)
        K=U-g.T@x; P=t*x.T@J@x
        cap=K-A-(K-A)@np.linalg.solve(E,K-A)
        peak=eigvalsh(B,A)[-1]**.5
        upper=(peak-1)/(peak+1)
        yield np.linalg.norm(A@B-B@A)/np.linalg.norm(A)/np.linalg.norm(B),eigvalsh(P,K)[-1],upper,eigvalsh(cap-P,K)[0]
data=np.array([v for _ in range(100) for v in stress()])
print('samples',len(data),'max noncommutativity alpha worst cap ratio lowest adaptive slack',*data[:,:2].max(0),np.max(data[:,1]/data[:,2]),data[:,3].min())
assert data[:,3].min()>-1e-10
# two opposing two-site cells with unit internal odd eigenvalue
a,b=.2025,2.1025
A=2*a*b/(a+b);B=(a+b)/2
for t in [4*B*np.sqrt(A/B)]:
    H=np.array([[1,-1],[-1,1]])/2
    def energy(u):
        # x_jg=(-1)^j v_g, b_0=(a,b), b_1=(b,a)
        v=np.linalg.solve(4*B*np.eye(2)+u*H,np.array([a-b,b-a]))
        return np.mean([np.mean(d*(1-2*(-1)**j*v)**2) for j,d in enumerate([np.array([a,b]),np.array([b,a])])])+u*v@H@v/2
    alpha=(energy(t*1.00001)-energy(t*.99999))/(.00002*energy(t))
    print('saturation t',t,'alpha',alpha,'bound',(np.sqrt(B)-np.sqrt(A))/(np.sqrt(B)+np.sqrt(A)))
# two labels, unequal spatially constant per-label stiffnesses, finite q wave
# lambda= B d +t/2 - sqrt((a-b)^2*d^2/4+t^2/4)
for k in [.01,.1,.8]:
    d=4*np.sin(k/2)**2
    t=1
    r=np.hypot((a-b)*d,t)
    lam=B*d+(t-r)/2
    print('finite k',k,'A=B',B,'long-wave cap 0, finite-k alpha',t*(1-t/r)/(2*lam))
