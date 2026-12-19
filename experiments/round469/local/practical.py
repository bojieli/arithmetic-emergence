from jets import *
A=np.stack([a for t,a in coeff.items() if len(t)<=2])
Z=np.linalg.svd(A,full_matrices=False)[2][15:].T
terms=[t for t in coeff if len(t)==3]
weights=np.stack([coeff[t] for t in terms])@Z
M=np.eye(625)*.75
M[np.arange(625)[:,None],nb]=-.125
lam,P=np.linalg.eigh(M)
assert abs(lam[0])<1e-12
lam[0]=1
def rows(t):
    v=(1-np.cos(np.sqrt(lam)*t))/lam
    v[0]=t*t/2
    x=P@(P[0]*v)
    X=x[g]
    i,j,k=np.array(terms).T
    return (X[:,i]*X[:,j]*X[:,k])@weights
for T in (1,4,8,16):
    D=np.vstack([rows(t) for t in np.arange(1,33)*T/32])
    s=np.linalg.svd(D,compute_uv=False)
    print(T,'smax smin',s[0],s[-1],'smin/smax',s[-1]/s[0],'SNR>1',sum(s>1e-5),'of',len(s))
