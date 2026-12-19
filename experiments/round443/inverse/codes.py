import numpy as np
from world import instrument
from predict import hessian
rng=np.random.default_rng(444)
n=625

def coded(probe,A,noise):
    def diff(h):
        return (probe(1-h*A)-probe(1+h*A)+rng.normal(0,noise*2**.5,A.shape))/(2*h)
    return 6*A-8*(4*diff(1/128)-diff(1/64))/3

def greedy(A,S):
    S=S.copy()
    out=np.zeros((n,n),dtype=int)
    for _ in range(6):
        corr=A.T@S
        corr[out>0]=-np.inf
        idx=corr.argmax(axis=0)
        out[np.arange(n),idx]=1
        S-=A[:,idx]
    return out

def newton(S):
    # P_k for k=1,...,6. coefficient c_i = −sum c_(i−j)P_j/i
    ps=S[:6]+1j*S[6:]
    c=[np.ones(n)]
    for i in range(1,7):c.append(-sum(c[i-j]*ps[j-1] for j in range(1,i+1))/i)
    out=np.zeros((n,n),dtype=int)
    for i,row in enumerate(np.array(c).T):
        idx=np.rint(np.angle(np.roots(row))*n/(2*np.pi)).astype(int)%n
        out[i,idx]=1
    return out

A=np.exp(2j*np.pi/n*np.arange(1,7)[:,None]*np.arange(n))
A=np.vstack((A.real,A.imag))
for rep in range(8):
    perm=rng.permutation(n)
    truth=hessian(instrument('orig',perm=perm),n)<-.01
    B=rng.choice([-1.,1.],(128,n))
    for k in ['orig','edge','rev']:
        measure=instrument(k,perm=perm)
        S=coded(measure,B,1e-5)
        counts=np.rint(S)
        pred=greedy(B,counts)
        alg=newton(coded(measure,A,0))
        print(rep,k,'wrong sums',np.count_nonzero(counts!=B@truth),'missed edges',(truth*(1-pred)).sum(),'newton',(truth*(1-alg)).sum())

def extra(X):
    d=X[:,:8:2]-X[:,1:8:2]
    out=np.zeros_like(X)
    for i in range(4):
        out[:,2*i]=-np.prod(np.delete(d,i,axis=1),axis=1)
        out[:,2*i+1]=-out[:,2*i]
    return out
sign=rng.choice([-1.,1.],(128,n))
print('signed detections',np.count_nonzero(np.any(extra(sign)!=0,axis=1)))
