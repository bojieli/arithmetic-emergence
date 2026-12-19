"""All matrix ranks here are over Q. BLAS sums are exact because all operands
and all possible partial sums have magnitude <2^53, even without cancellation."""
from dynrank import B,inds,E,adj,np
from flint import fmpz_mat
rng=np.random.default_rng(4640)
P=np.rint(2500*E).astype(int)
assert np.array_equal(P@P,2500*P)
assert np.array_equal(adj@P,P)
assert np.array_equal(P,P.T)
assert np.trace(P)==2500*64
assert fmpz_mat(P[np.ix_(inds,inds)].tolist()).rank()==64
def spanrow(A,p=10007):
    a=A.copy()%p
    rows=[]
    i=0
    for j in range(a.shape[1]):
        r=np.flatnonzero(a[i:,j])
        if not len(r):continue
        a[[i,r[0]+i]]=a[[r[0]+i,i]]
        a[i]=a[i]*pow(int(a[i,j]),-1,p)%p
        a[i+1:]=(a[i+1:]-a[i+1:,j,None]*a[i])%p
        rows.append(j)
        i+=1
    return np.array(rows)
H=[]
D=[]
# Force response at site order 4, last triple need not include detector.
trial=rng.integers(0,625,size=(200,4))
columns=[]
for _ in range(155):
    seed=rng.choice(625,4,replace=False)
    columns.append(seed)
    v=P[seed].sum(0)
    assert abs(v).max()<=484 and 10000*484**4<2**53
    vals=v[B.reshape(-1,625)].astype(float)
    A=vals[:,inds]
    H.append(((A*(vals[:,0]**2)[:,None]).T@A)[np.triu_indices(64)])
    D.append((vals[:,trial[:,0]]*vals[:,trial[:,1]]*vals[:,trial[:,2]]*vals[:,trial[:,3]]).sum(0))
H=np.array(H,dtype=np.int64).T
D=np.array(D,dtype=np.int64).T
cols=spanrow(D)
print('witnesses independent',len(cols),flush=True)
H=H[:,cols];D=D[:,cols]
i=spanrow(H.T)
print('visible',len(i),flush=True)
C=fmpz_mat(H[i].tolist())
Z,d=C.nullspace()
print('null',d,flush=True)
Z=fmpz_mat([[Z[j,k] for k in range(d)] for j in range(H.shape[1])])
assert (fmpz_mat(H.tolist())*Z).is_zero()
R=fmpz_mat(D.tolist())*Z
assert R.rank()==d
print('verified all Hessian equations and nonzero fourth contraction')
for k in range(d):
    q=next(j for j in range(len(trial)) if R[j,k]!=0)
    print('witness',k,trial[q],len(str(abs(int(R[q,k])))),'digits')
np.savez_compressed('certificate.npz',inds=inds,columns=np.array(columns)[cols],trial=trial,H=H,D=D,Z=np.array(Z.tolist(),dtype=str))
