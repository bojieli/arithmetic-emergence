import numpy as np
def M(p,k):
    x=np.arange(p)
    L=np.roll(np.eye(p),1,axis=1)
    return (np.diag(4-2*np.cos(2*np.pi*k*x/p))-L-L.T)/8
def system(p,a):
    e,u=np.linalg.eigh(M(p,a))
    m=np.sqrt(e[0])
    return m,u[:,0]*np.sqrt(p)*np.sign(u[:,0].sum()),np.array([M(p,k)/m**2 for k in range(p)])
def signed(p,k):return (k+p//2)%p-p//2
def nstar(p,a):return p//(2*a)+1
def cases():
    for a in [1,2]:
        for p in [5,7,11,13]:yield p,a
