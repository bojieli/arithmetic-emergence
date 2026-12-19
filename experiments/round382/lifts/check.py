import numpy as np
from math import gcd,isqrt
err=0.;count=0;full=0;primes=[]
for n in range(2,65):
    a=np.arange(n)
    product=np.outer(a,a)%n
    phases=np.exp(2j*np.pi*a/n)
    ranks=[]
    for k in range(1,n):
        F=phases[(product*k)%n]
        expected=(k*(a[:,None]-a[None,:])%n==0)
        err=max(err,np.max(abs(F.conj().T@F/n-expected)))
        rank=np.linalg.matrix_rank(F,tol=1e-8)
        assert rank==n//gcd(k,n)
        count+=1;ranks.append(rank)
        if rank==n:full+=1
        if k==1:
            T=np.eye(n);U=F/np.sqrt(n)
            for m in range(1,9):
                T=U@T
                err=max(err,np.max(abs(T.conj().T@T-np.eye(n))))
                if m==2:err=max(err,np.max(abs(T-np.eye(n)[(-a)%n])))
    if min(ranks)==n:primes.append(n)
    assert (min(ranks)==n)==all(n%p for p in range(2,isqrt(n)+1))
    if n in [5,6,12]:print(n,ranks)
print('cases',count,'full',full,'primes',primes,'max err',err)
assert err<1e-10
