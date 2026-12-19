from itertools import product
import numpy as np
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
def code(V):return V%5@np.array([125,25,5,1])
def right(a,b,c,d):
    return code(V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])
def left(a,b,c,d):
    return code(V+[a,b,c,d]+V[:,1,None]*[0,0,a,0])
hops=right(1,0,0,0),right(0,1,0,0),right(0,0,0,1)
M=6*np.eye(N)
for j in hops:
    M[np.arange(N),j]-=1
    M[j,np.arange(N)]-=1
M/=8
for v in V:
    T=left(*v)
    assert all(np.array_equal(g[T],T[g]) for g in hops)
e,U=np.linalg.eigh(M)
ev,ind,mult=np.unique(e.round(10),return_index=True,return_counts=True)
E=[U[:,i:i+m] for i,m in zip(ind,mult)]
Proj=np.stack([N*W[0]@W.T for W in E])
# P normalized kernel at identity. Cijk = <Pi Pj,Pk> by transitivity
C=np.einsum('ir,jr,kr->ijk',Proj,Proj,Proj,optimize=True)/N
print('symmetry-verified, trace, ranks, min structural weight')
print(N,np.trace(M@M),len(ev),mult,C.min())
assert C.min()>-1e-9
err=np.max(abs(C.sum(axis=2)-mult[:,None]*mult))
print('max Parseval residual',err)
assert err<1.e-9
C[abs(C)<1e-9]=0.
lam=ev[:,None,None]+ev[None,:,None]+ev[None,None,:]
eps=1e-8
print('cut index, lambda, rank, relative product l2 defect, quadratic l2 defect / rank, lightest higher gap, closure rank when whole eigenspaces taken')
rows=[]
for s,m in enumerate(ev):
    n=sum(mult[:s+1])
    c=C[:s+1,:s+1,s+1:]
    b=(lam**2*C)[:s+1,:s+1,s+1:]
    hits=np.flatnonzero(c.sum(axis=(0,1))>eps)
    gap=ev[s+1+hits.min()] if len(hits) else np.nan
    required=set(range(s+1))
    while True:
        i=sorted(required)
        out=required|set(np.flatnonzero(C[i][:,i].sum(axis=(0,1))>eps))
        if required==out:break
        required=out
    delta=np.sqrt(c.sum())/n
    force=np.sqrt(b.sum())/n
    print(s,'%.9g'%m,n,'%.8g'%delta,'%.8g'%force,'%.8g'%gap,sum(mult[list(required)]))
    rows.append([s,m,n,delta,force,gap,sum(mult[list(required)])])
    if 0<s<len(ev)-1:
        assert force>=delta*(2*ev[1]+ev[s+1])-1e-9
        assert delta>1.e-4
np.savetxt('cutoff.csv',rows,delimiter=',',header='index,lambda,rank,product_defect,quadratic_defect,next_gap,whole_eigenspace_rank')
print('lightest pair projected weights')
for s,v in enumerate(C[1,1]):
    if v:print(s,ev[s],v,v*(ev[s]+2*ev[1])**2)
print('minimum nonzero row separation of normalized kernel for lightest projector')
sep=2*(Proj[1,0]-Proj[1])
print(V[abs(sep)<eps], np.sqrt(min(sep[sep>eps])))
assert np.array_equal(np.flatnonzero(abs(sep)<eps),np.arange(5))
print('w independence of lightest',abs(E[1][hops[2]]-E[1]).max())
# A real witness at first cutoff via exact quadratic symmetric finite difference
def F(X):return X*(M@(X*X))/2
P=E[0]@E[0].T+E[1]@E[1].T
u=Proj[1]/np.sqrt(mult[1]);v=Proj[1][left(1,1,0,0)]/np.sqrt(mult[1])
B=M@(u*v)+(M@u)*v+(M@v)*u
H=F(1+u+v)-F(1+u-v)-F(1-u+v)+F(1-u-v)
print('polarization error',abs(H/4-B).max())
rms=lambda z:np.linalg.norm(z)/np.sqrt(N)
print('u,v rms, product outgoing, Hessian outgoing',rms(u),rms(v),rms(u*v-P@(u*v)),rms(B-P@B))
print('sample x2 leakage, order relative to amplitude')
for a in 2.**(-np.arange(3,11)):
    x=F(1+a*u)
    print(a,rms(x-P@x),rms(x-P@x)/a**2)
