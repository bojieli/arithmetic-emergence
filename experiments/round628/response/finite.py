from nonlinear import *
from retrieve import recover
from scipy.sparse import csr_matrix
def combine(records):
    """records[polarity, magnitude index, site, time], calibrated ratios 1:2:3."""
    m=np.array([1.,2.,3.])*1e-6
    coef=np.array([1.5,-.6,.1])
    return np.einsum('i,ijk->jk',coef/(2*m),records[0]-records[1])
def simulate(nw,kind):
    N=nw*125
    M,C=make(nw)
    if kind=='Abelian':M=C
    if kind=='carry':M=carry(M,nw,2 if nw==1 else 3)
    truth=kernels(M)[1][1:3].T/ranks(nw)
    L=csr_matrix(M)
    # Exclude numerically spurious near-zero entries of Laplacian in the vacuum by evolving X−1.
    h=1/64
    v=np.zeros((N,6))
    v[0]=1e-6*np.array([1,2,3,-1,-2,-3])
    x=np.zeros_like(v)
    def f(x):return -.5*(1+x)*(L@(x*(2+x)))
    R=[x.copy()]
    for j in range(160*64):
        a=f(x);b=f(x+h*v/2)
        c=f(x+h*v/2+h*h*a/4);d=f(x+h*v+h*h*b/2)
        x+=h*v+h*h*(a+b+c)/6
        v+=h*(a+2*b+2*c+d)/6
        if (j+1)%128==0:R.append(x.copy())
    rng=np.random.default_rng(629+N)
    g=rng.uniform(.75,1.25,N)
    data=np.stack(R).transpose(2,1,0).reshape(2,3,N,81)*g[None,None,:,None]
    print('case',N,kind,'peak',abs(data).max())
    assert np.max(abs(data))<25e-6
    for bits in (20,22,24,28):
        q=50e-6/2**bits
        adc=np.rint(data/q).astype(np.int32)
        output=recover(combine(q*adc))
        print('bits',bits,'normalized',abs(output-truth).max(0),'bottleneck',abs(np.sort(output,axis=0)-np.sort(truth,axis=0)).max(0))
        if bits==24 and kind=='native':
            np.savez_compressed(f'finite{N}.npz',adc=adc,q=q)
            np.savetxt(f'finite{N}.csv',np.sort(output,axis=0),delimiter=',')
if __name__=='__main__':
    for nw in (1,5):
        simulate(nw,'native')
        if nw==1:
            for k in ('Abelian','carry'):simulate(nw,k)
