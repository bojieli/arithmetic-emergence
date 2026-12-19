from search import *
from scipy.spatial import ConvexHull
def rows(nw):
    M,C=make(nw)
    e,K=kernels(M);e[0]=0
    T=np.einsum('ix,jx,lx->ijl',K,K,K,optimize=True)/len(M)
    ranks=np.rint(K[:,0]).astype(int)
    for i in range(1,len(e)):
        for j in range(i+1,len(e)):
            a,b=e[i],e[j]
            v=(a**.5+np.array([1,-1])*b**.5)**2
            if min(abs(e[None,:]-v[:,None]).ravel())<1e-9:continue
            w=((a+b+e)/(e[None,:]-v[:,None])).T
            si=T[i,j]@w
            mass=ranks[i]*ranks[j]
            for k in np.flatnonzero(T[i,j]>1e-7):
                if k==0:continue
                pts=np.delete(w[1:],k-1,axis=0)
                H=ConvexHull(pts).equations
                count=np.arange(0,mass+1,2)
                r=(si[:,None]-w[k,:,None]*count)
                dist=(H[:,:-1]@r+H[:,-1:]*(mass-count)).max(axis=0)
                yield dist.min(),i,j,k,T[i,j,k],*si,*(e[k]-v)
if __name__=='__main__':
    for nw in [1,5]:
        a=sorted(rows(nw),reverse=True);print('positive',sum(r[0]>0 for r in a))
        for q in a[:8]:print(*q)
