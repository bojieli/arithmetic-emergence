from symmetry import graph
import numpy as np
from scipy.linalg import eigvalsh
V,M=graph(25)
m=np.linalg.eigvalsh(M)
r=4
N=len(m)
ix=np.arange(r)
A=np.array([.5,1.,1.1,1.4])
B=np.array([.5,1.,1.5,3.])
# arithmetic(A)=1 and harmonic(B)=1
print('Ah Bh',A.mean(),len(B)/sum(1/B))
def bloch(a,b,k,h):
    # periodic cell coordinate times e^{ikx}
    f=np.exp(1j*k*h)*np.roll(np.eye(r),-1,axis=0)-np.eye(r)
    D=np.kron(f,np.eye(N))/h
    K=np.kron(np.eye(r),M)+D.conj().T@(b.ravel()[:,None]*D)
    return eigvalsh(K,np.diag(a.ravel()))[:N]
def effective(a,b,k):
    abar=a.mean(axis=0)
    bh=1/np.mean(1/b,axis=0)
    return eigvalsh(M+np.diag(bh*k*k),np.diag(abar))
def values(z):return ' '.join('%.6g'%y for y in z)
def measure(name,a,b):
    print(name,'micro speeds min/max',values([np.min(np.sqrt(b/a)),np.max(np.sqrt(b/a))]))
    for k in [0.,.25,.8]:
        target=effective(a,b,k)
        ref=m+k*k
        print('k',k,'effective/canonical max abs diff',np.max(abs(ref-target)))
        last=None
        for h in [.25,.125,.0625,.03125,.015625,.0078125]:
            w=bloch(a,b,k,h)
            err=np.max(abs(w-target))
            r=np.log2(last/err) if last else 0.
            print(' h',h,'max abs err, order, diff from canonical',values([err,r,np.max(abs(w-ref))]))
            last=err
        nz=target>1e-7
        print('max rel err at finest',np.max(abs(w[nz]/target[nz]-1)))
        assert np.max(abs(w[nz]/target[nz]-1))<.001
z=(ix[:,None]+V[:,0]+V[:,2])%r
for i in ['identical','staggered','biased','residue']:
    g=ix[:,None]+np.zeros_like(z) if i=='identical' else z
    bias=1+.3*np.cos(2*np.pi*V[:,0]/5)
    a=A[g]
    b=B[g]
    if i=='biased':b=b*bias
    if i=='residue':a,b=np.ones_like(z),bias*np.ones_like(z)
    measure(i,a,b)
