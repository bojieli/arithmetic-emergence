from edge import *
def matrix(q):
    r,A,w=load(q);h=r[1]-r[0];N=4;d=(2*N+1)*n
    G=lap(r,w,h,N,A[-1,0].mean())
    F,_,D=kernel(A,True)
    H=sp.bsr_matrix((D,np.arange(len(r)),np.arange(len(r)+1)),shape=G.shape)
    B=(G+H).tocsc()
    T=np.zeros((9,9))
    for j in range(1,5):T[2*j,2*j-1]=j;T[2*j-1,2*j]=-j
    J=sp.kron(sp.eye(len(r)),sp.kron(T,sp.eye(n)),format='csc')
    u=np.zeros((d,d));u[:n,:n]=weights/25
    edge=sp.block_diag((sp.csr_matrix((len(r)*d-d,len(r)*d-d)),u/h**2),format='csc')
    def center(a):return CubicSpline(np.r_[-r[:3][::-1],r[:4]],np.concatenate([a[:3][::-1],a[:4]]))(0)
    a=center(A)[:,lookup]
    u=a[1]+1j*a[2];b=a[0].mean()
    p=np.linalg.norm(u)/b
    def read(Z):
        z=center(Z)[:,lookup]
        dp=p*((a[1]@z[1]+a[2]@z[2])/np.linalg.norm(u)**2-z[0].mean()/b)
        dy=-(a[1]@z[2]-a[2]@z[1])/(w*np.linalg.norm(u)**2)
        return dp,dy
    def solve(om):
        k=2*np.arcsin(h*om/2)/h
        D=B+2j*w*om*J-om**2*sp.eye(len(r)*d,format='csc')-np.expm1(1j*k*h)*edge-adjust(A,w,h,om)
        f=np.zeros(len(r)*d,complex)
        f[-d:-d+n]=np.exp(-1j*k*r[-1])*np.sin(k*h)/(om*h*h)
        v=sp.linalg.spsolve(D,f,permc_spec='NATURAL').reshape(A.shape)/r[:,None,None]
        dp,dy=read(v)
        return np.array([dp,-1j*om*dy-1,(-1j*om*dy-1)/dp])
    return solve
if __name__=='__main__':
    for q in paths:
        f=matrix(q)
        for om in (.0005,.001,.0015,.002,.003,.004,.005,.007,.01,.015,.02,.025):
            x=f(om)
            print(q,om,*np.stack([x.real,x.imag],axis=1).ravel(),flush=True)
