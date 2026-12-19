from fit import *
L=range(4)
target=truth
W=[8,9]
def calc(ids,beta,r,tangent):
    if r<0:
        return (4*response(ids,beta,tangent,-r)-response(ids,beta,tangent,-r//2))/3
    return response(ids,beta,tangent,r)
def data_at(r):
    obs=calc(L,target,r,False)[...,0].ravel()
    wave=calc(W,target,r,False)[...,0]
    wave0=calc(W,np.zeros(31),r,False)[...,0]
    return obs,wave,wave0
noise=np.random.default_rng(980).normal(size=80000)*1e-7
for r in [128,-128]:
    obs,wave,wave0=data_at(r)
    for rate in ([32,64,-64] if r==128 else [-64]):
        beta=np.zeros(31)
        for i in range(3):
            y=calc(L,beta,rate,True)
            J=y[...,1:].reshape(-1,31)
            b=y[...,0].ravel()
            beta=ridge(J,1e-7)@(obs+noise-b+J@beta)
        out=calc(W,beta,rate,False)[...,0]
        print(r,rate,np.linalg.norm(beta-target)/.01,'wave',*[norm(a)/norm(b) for a,b in zip(out-wave,wave-wave0)])
