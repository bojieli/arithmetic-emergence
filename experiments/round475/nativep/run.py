from balance import *
w0=.394591845/.4156269377774534
w=float(sys.argv[2]) or w0
h=float(sys.argv[3]);R=int(sys.argv[4]);nmax=int(sys.argv[5])
tag=f'p{p}_{w:.7f}_{h}_{R}'
r=np.arange(h/2,R,h)
def seed():
    d=np.load('sol1.0.npz')
    s=np.sqrt((1-w)/(1-w0))
    Y,u=[np.array([np.interp(r*s/.4156269377774534,d['r'],a) for a in d[key]]).T for key in ['Y','u']]
    ev,V=np.linalg.eigh(M(2))
    u1=V[:,0]*np.sqrt(p)*np.sign(V[0,0])
    return np.stack([1+(Y.mean(axis=1)[:,None]-1)*s**2*np.ones(p),np.sqrt((u*u).mean(axis=1))[:,None]*u1*s**2],axis=2)
def stats(X,N):
    q=0.;power=0.;tp=0.;ta=0.;bad=[]
    for j in range(1,N+1):
        A=X[:,:,1] if j==1 else X[:,:,2*j-2]+1j*X[:,:,2*j-1]
        ev,W=np.linalg.eigh(M(2*j))
        Y=X[-1,:,0].mean()
        if np.any(((j*w)**2>ev*Y**2)&((j*w)**2<ev)): bad.append(j)
        k=np.sqrt((j*w)**2-ev*Y**2+0j)
        z=np.exp(2j*np.arcsin(h*k/2))
        P=4*np.pi/p*j*w*z.imag/h*abs((r[-1]*A[-1])@W)**2
        signed=(2*j+p//2)%p-p//2
        Q=4*np.pi/p*h*j*w*np.sum(abs(A[r<80]*r[r<80,None])**2)*signed/2
        q+=Q;power+=sum(P);tp+=sum(P)*(signed/2/j-1)/w
        print('harm',j,signed,Q,sum(P),P.argmax())
    print('stats',tag,N,'m',m,'power',power,'Q80',q,'torque',tp,'bad',bad,flush=True)
X=seed()
for N in range(1,nmax+1):
    if N>1:X=np.pad(X,((0,0),(0,0),(0,2)))
    X=solve(r,h,w,N,X)
    if X is None:break
    stats(X,N)
    np.savez_compressed(f'{tag}_{N}.npz',X=X,r=r,w=w,m=m,p=p)
