import sys
from pathlib import Path
sys.path.insert(0,str(next(Path('../..').glob('round600/*/bands.py')).parent))
from bands import *
def relevant(nw):
    M,C=make(nw)
    e,K=kernels(M);e[0]=0
    T=np.einsum('ix,jx,lx->ijl',K,K,K,optimize=True)/len(M)
    ranks=np.rint(K[:,0]).astype(int)
    for i in range(1,len(e)):
        for j in range(i,len(e)):
            for sign in [1,-1]:
                if i==j and sign==-1:continue
                a,b=e[i],e[j]
                v=(a**.5+sign*b**.5)**2
                if min(abs(e-v))<1e-9:continue
                w=(a+b+e)/(e-v)
                S=w@T[i,j]
                zero=ranks[i] if i==j else 0
                mass=ranks[i]*ranks[j]-zero
                k=1+np.abs(e[1:]-v).argmin()
                remain=np.delete(w[1:],k-1)
                count=np.arange(0,mass+1,2)
                target=S-zero*w[0]-w[k]*count
                dist=np.maximum(target-remain.max()*(mass-count),remain.min()*(mass-count)-target)
                yield (dist.min(),i,j,sign,k,T[i,j,k],w[k],S,e[k]-v,mass,remain.min(),remain.max())
if __name__=='__main__':
    for nw in [1,5]:
        rows=sorted(relevant(nw),reverse=True)
        print('nw',nw,'success',sum(q[0]>0 for q in rows))
        for row in rows[:10]:print(*row)
