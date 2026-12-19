from weak import *
from scipy.linalg import null_space
from scipy.sparse import bmat,csr_matrix
import mixed,glob
from functools import lru_cache
def setup(name,sign):
    src=np.load(name)
    r,w=src['r'],src['w']
    h=r[1]-r[0]
    a={m:z[:,mixed.lookup] for m,z in mixed.unpack(src['A']).items()}
    n=len(a)//2
    C=np.eye(25)[:,mixed.sub]
    C=C+sign*C[mixed.inv]
    if sign<0:C=C[:,1:]
    C=C/np.linalg.norm(C,axis=0)
    k=C.shape[1];d=k*(2*n+1);L=len(r)
    modes=range(-n,n+1)
    T=np.zeros((2*n+1,2*n+1),complex)
    T[0,0]=1
    for m in range(1,n+1):
        T[m,2*m-1:2*m+1]=np.array([1,1j])/np.sqrt(2)
        T[-m]=T[m].conj()
    H=np.zeros((L,len(modes),k,len(modes),k))
    F=np.zeros((L,len(modes),k))
    phase=np.zeros_like(F)
    Hout=np.zeros((d,d))
    D=np.zeros((2*n+1,2*n+1))
    @lru_cache(None)
    def mat(t):return C.T@dense(t*2)@C
    for i in range(n+1):
        for j in modes:
            g=sum(a[t]*a[i-j-t] for t in a if i-j-t in a)@dense(2*(i-j)).T/2
            J=np.eye(k)*(g[:,mixed.sub if sign==1 else mixed.sub[1:]])[:,None,:]
            for t in a:
                if i-j-t in a:
                    sub=mixed.sub if sign==1 else mixed.sub[1:]
                    J+=a[i-j-t][:,sub,None]*mat(j+t)*a[t][:,None,sub]
            for u in np.flatnonzero(T[i]):
                for v in np.flatnonzero(T[j]):
                    H[:,u,:,v,:]+=((1 if i==0 else 2)*T[i,u].conj()*T[j,v]*J).real
        val,V=np.linalg.eigh(mat(i))
        p=np.sqrt((i*w)**2-val*a[0][-1].mean()**2+0j)
        ghost=(V*np.exp(2j*np.arcsin(h*p/2)))@V.conj().T
        if i==0:ghost=np.eye(k)
        if i:D[2*i-1,2*i]=i*w;D[2*i,2*i-1]=-i*w
        for u in np.flatnonzero(T[i]):
            for v in np.flatnonzero(T[i]):
                H[-1,u,:,v,:]-=((1 if i==0 else 2)*T[i,u].conj()*T[i,v]*ghost).real/h**2
            F[:,u,:]=((1 if i==0 else 2)*T[i,u].conj()*(a[i]@C)).real*r[:,None]*i**2*w
            phase[:,u,:]=((1 if i==0 else 2)*T[i,u].conj()*(a[i]@C)).imag*r[:,None]*i
    K=diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
    K[0,0]+=1/h**2
    op=bsr_matrix((H.reshape(L,d,d),np.arange(L),np.arange(L+1)),shape=(L*d,L*d))+kron(K,eye(d),format='csr')+kron(eye(L),np.kron(D@D,np.eye(k)))
    co=a[1]@U.conj()/12.5
    profile=np.linalg.norm(co,axis=1)*r
    profile/=np.linalg.norm(profile)
    c0=np.sum(co*(profile*r)[:,None],axis=0)
    c0/=np.linalg.norm(c0)
    P=np.eye(5)[:,:3];P=P+sign*P[(-np.arange(5))%5]
    if sign<0:P=P[:,1:]
    P=P/np.linalg.norm(P,axis=0)
    if sign>0:P=P@null_space((c0.conj()@P)[None,:])
    Z=C.T@U@P/np.sqrt(12.5)
    Z=np.hstack([Z,1j*Z])
    proj=np.zeros((L,2*n+1,k,4))
    proj[:,1]=profile[:,None,None]*Z.real;proj[:,2]=profile[:,None,None]*Z.imag
    proj=proj.reshape(L*d,4)
    op=op.tocsc()
    W=np.column_stack([phase.ravel(),2*F.ravel()])/np.sqrt(np.sum(phase**2)) if sign>0 else None
    def solve(Q):
        if W is None:return spsolve(Q,proj,permc_spec='NATURAL')
        Y=spsolve(Q,np.column_stack([proj,W]),permc_spec='NATURAL')
        return Y[:,:4]-Y[:,4:]@np.linalg.solve(W.T@Y[:,4:]+np.diag([0.,1.]),W.T@Y[:,:4])
    X=solve(op)
    eff=np.linalg.inv(proj.T@X)
    fact=np.sum(np.linalg.norm(co,axis=1)**4*r**2)/np.sum(np.linalg.norm(co,axis=1)**2*r**2)
    J=np.kron(np.array([[0,1],[-1,0]]),np.eye(2))
    print(name,sign,'fac',fact,'mass',abs(c0).round(4),'antisym',np.linalg.norm(eff-eff.T)/fact,'eig',np.linalg.eigvalsh((eff+eff.T)/2)/fact,'dyn',np.linalg.eigvals(J@eff/(2*w)),flush=True)
    if sign<0 and np.linalg.det(eff)<0:
        kin=kron(eye(L),np.kron(D,np.eye(k)),format='csc')
        def objective(g):
            Y=solve(op+2*g*kin+g*g*eye(L*d,format='csc'))
            return np.linalg.det(np.linalg.inv(proj.T@Y)/fact)
        root=brentq(objective,0,.0001,xtol=1.e-10)

        print('odd instability',name,root,flush=True)
        A=op+2*root*kin+root**2*eye(L*d,format='csc')
        pin=proj.copy()
        pin[:round(5/h)*d]=0
        pin[(1+round(5/h))*d:]=0
        pin/=np.linalg.norm(pin,axis=0)
        pin=csr_matrix(pin)
        Y=spsolve(A+pin@pin.T,pin.toarray(),permc_spec='NATURAL')
        eig=Y@np.linalg.svd(np.eye(4)-pin.T@Y)[-1][-1]
        print('relative residual',np.linalg.norm(A@eig)/np.linalg.norm(eig))
        fields=eig.reshape(L,2*n+1,k)@C.T/r[:,None,None]
        fields[:,1:]/=np.sqrt(2)
        da=mixed.unpack(fields)
        rr=np.arange(4002)*.25
        Q=np.zeros((len(rr),25,5));P=Q.copy()
        for j in range(n+1):
            v=mixed.CubicSpline(np.r_[-r[0],r],np.concatenate([da[j][:1],da[j]]))(rr.clip(max=r[-1]))
            v*=np.cos(.5*np.pi*np.clip((rr-200)/80,0,1))[:,None]**2
            v=v[:,:,None]*np.exp(4j*np.pi*j*np.arange(5)/5)
            Q+=(2 if j else 1)*v.real;P+=2*j*w*v.imag
        P+=root*Q
        norm=np.max(np.sqrt(Q**2+(P/w)**2))
        print('normalization',norm)
        np.savez_compressed('unstable.npz',dX=(Q/norm).reshape(-1,5,5,5),dP=(P/norm).reshape(-1,5,5,5),r=rr,w=w,gamma=root)
setup('../r486/rawm0.394591845_0.5_500.0_4_0.npz',-1)
