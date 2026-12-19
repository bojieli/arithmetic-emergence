import numpy as np
from world import instrument
from predict import hessian
p=631
n=625
rng=np.random.default_rng(445)
def design():
    power=np.arange(n)[None,:]**np.arange(1,7)[:,None]%p
    bit=(power[:,None,:]>>np.arange(10)[None,:,None])&1
    return (2*bit-1).reshape(60,n)

def measure(probe,A):
    def diff(h):
        return (probe(1-h*A)-probe(1+h*A)+rng.normal(0,1e-5*2**.5,A.shape))/(2*h)
    return 6*A-8*(4*diff(1/128)-diff(1/64))/3

def solve(count):
    ones=np.rint((count+6)/2).astype(int)
    ps=((ones.reshape(6,10,n)<<np.arange(10)[None,:,None]).sum(1))%p
    c=[np.ones(n,dtype=int)]
    for i in range(1,7):c.append(-sum(c[i-j]*ps[j-1] for j in range(1,i+1))*pow(i,-1,p)%p)
    y=c[0][:,None]
    for row in c[1:]:
        y=(y*np.arange(n)+row[:,None])%p
    return y==0

A=design()
for rep in range(8):
    perm=rng.permutation(n)
    truth=hessian(instrument('orig',perm=perm),n)<-.01
    for k in ['orig','edge','rev']:
        probe=instrument(k,perm=perm)
        count=measure(probe,A)
        pred=solve(count)
        print(rep,k,'max error',np.max(abs(count-A@truth)),'wrong edges',np.count_nonzero(pred!=truth))
