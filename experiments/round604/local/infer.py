from points import *
I=np.eye(4)
subsets={'three':P[:2],'pair':I[[2]]-I[[3]],'axial':I[[0,2]],'single':I[[2]],'center':I[[1]]}
def search(m,x,M,D=280):
    n=len(x)
    z=np.diff(x@M.T,axis=0).ravel()
    A=np.diff(np.einsum('ij,tjk->tik',M,m.T[np.argmin(abs(m.Ds-D))]),axis=0)
    score=[]
    for t in range(482-n):
        B=A[t:t+n-1].reshape(len(z),-1)
        p=np.linalg.lstsq(B,z,rcond=1e-9)[0]
        score.append(np.linalg.norm(B@p-z) if p[0]>0 else np.inf)
    return np.argsort(score)
def profile(m,x,M,k=5):
    starts=np.unique([search(m,x,M,D)[:k] for D in m.Ds])
    results=[]
    for t in starts:
        D,g,loss=m.affine(m.context(x,M,t))
        results.append((loss,t,D,g))
    results.sort()
    loss,t,D,g=results[0]
    return t,D,g,results[1][0]/loss
