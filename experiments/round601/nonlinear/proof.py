from pathlib import Path
import sys,numpy as np
sys.path.insert(0,str(next(Path('../..').glob('round600/*/bands.py')).parent))
from bands import graph,make,kernels
p=61
inv=lambda x:pow(int(x),-1,p)
r=26
assert r*r%p==5 and (70+2*r)%p==0
l=(15-r)*inv(32)%p
m=(15+r)*inv(32)%p
u,v=[(5+t)*inv(16)%p for t in [-r,r]]
neutral=[0,u,v,2*u,2*v,u+v]
other=[(5+t)*inv(8)%p for t in [30,-30,9,-9]]
assert all((t*t*2-5-sign*r)%p==0 for t,sign in [(30,1),(9,-1)])
assert all((t*t-70+2*r)%p !=0 for t in range(p))
regular=[j%p for j in neutral+other]
print('a',l,'4a',4*l%p,'regular',regular,'quadratic',m,(70-2*r)*inv(32**2)%p)
for shift in [0,u,v]:
    vals=[(k+shift)%p for k in regular+[l,l]]
    assert 4*l%p not in vals
    assert vals.count(l)==(2 if shift==0 else 0)
    print('shift',shift,vals)
def residue():
    V,edges=graph(1);N=len(V)
    M=((6*np.eye(N,dtype=int)-np.eye(N,dtype=int)[edges].sum(0))*inv(8))%p
    I=np.eye(N,dtype=int)
    Q=(M-m*I)%p
    B=(Q@Q-(70-2*r)*inv(32**2)*I)%p
    b=((l-m)**2-(70-2*r)*inv(32**2))%p
    for y in regular:
        B=((M-y*I)@B)%p
        b=b*(l-y)%p
    W=((M-l*I)@B*inv(b))%p
    assert not ((M-l*I)@W%p).any()
    x=N*W[:,0]%p
    # rational function of M via Gauss-Jordan
    A=np.column_stack([M-4*l*I,(M+2*l*I)[:,0]*N])%p
    for i in range(N):
        k=i+np.flatnonzero(A[i:,i])[0]
        A[[k,i]]=A[[i,k]]
        A[i]=A[i]*inv(A[i,i])%p
        col=A[:,i].copy(); col[i]=0
        A=(A-col[:,None]*A[i])%p
    assert np.array_equal(A[:,:N],I)
    num=int((x*x@A[:,-1])*inv(N))%p
    print(np.unique(x,return_counts=True));print('Q(a)',b,'x first',x[:10],'residue',num)
    return num
if __name__=='__main__':
    assert residue()==49
    for nw in [1,5]:
        for A in make(nw):
            vals,K=kernels(A)
            l=vals[1]
            vals[0]=0;w=np.sqrt(np.maximum(vals,0))
            for sig in [1,-1]:
                dist=abs(w[:,None]+sig*w[None,:]-2*w[1])
                if sig==1:dist[1,1]=np.inf
                print(nw,sig,'closest',np.unravel_index(np.argmin(dist),dist.shape),dist.min())
            T=(K[1]**2)@K.T/len(A)
            z=T@((2*l+vals)/(vals-4*l))
            print('S',z,'cos coef',z/(4*l*len(A)**2))
