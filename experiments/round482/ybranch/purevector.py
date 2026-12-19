from hill import *
from scipy.interpolate import CubicSpline
def export(w,h,R,N,q):
    A,U,F=system(w,h,R,N,q)
    B=U.copy().reshape(-1,5*(2*N+1),2)
    k=round(20/h)
    B[:k]=0;B[k+1:]=0
    B=B.reshape(-1,2);B/=np.linalg.norm(B,axis=0)
    from scipy.sparse import csr_matrix
    P=csr_matrix(B)
    def pencil(g):
        Q=A+diags(g*g-2j*g*F)
        V=spsolve((Q+P@P.T).tocsc(),B,permc_spec='NATURAL')
        return np.eye(2)-B.T@V,V,Q
    gamma=brentq(lambda g:np.linalg.det(pencil(g)[0]).real,0,0.00012 if w>.41 else .0012,xtol=1e-13)
    D,Y,Q=pencil(gamma)
    v=Y@np.linalg.svd(D)[-1][-1].conj()
    print(w,gamma,np.linalg.norm(Q@v)/np.linalg.norm(v))
    r=np.arange(.5*h,R,h)
    rr=np.arange(4002)*.25
    vr=v.reshape(len(r),2*N+1,5)/r[:,None,None]
    ar=CubicSpline(np.r_[-r[0],r],np.concatenate([vr[:1],vr]))(rr.clip(max=r[-1]))
    X=np.zeros((len(rr),5,5,5));V=X.copy()
    for m in range(-N,N+1):
        Y=ar[:,m+N,:,None,None]*np.exp(2j*np.pi*(q*np.arange(5)[:,None]+2*m*np.arange(5))/5)
        if abs(m)>=2:Y*=np.cos(np.clip((rr-200)/80,0,1)*np.pi/2)[:,None,None,None]**2
        X+=Y.real;V+=((gamma-1j*m*w)*Y).real
    norm=np.max(np.sqrt(X*X+(V/w)**2))
    np.savez_compressed(f'pure{w}.npz',r=rr,dX=X/norm,dP=V/norm,w=w,gamma=gamma)
for w in [.414,.412,.407,.394591845]:export(w,.5,400,4,1)
