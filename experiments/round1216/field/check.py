import numpy as np
from scipy.interpolate import PchipInterpolator
for h in (.25,.125):
 for k in (1,2):
    a,b=[np.loadtxt(f'compact_{h}_{j}.dat') for j in (0,k)]
    z=np.loadtxt(f'{h}_{k}.dat')
    assert np.max(abs(z[:,13:18]-b[:,3:8]))<1e-13
    x=b[:,3];t=b[:,0]
    v=pos=0
    for i in range(18,len(t)-1):
        old=v
        v+=(1-np.exp(-.25/6))*(b[i-16,23]-v)
        pos+=.25*v+10.25*(v-old)
        assert abs(pos-x[i+1])<1e-10
    tau=np.r_[0,np.sqrt(.25**2-np.diff(x)**2/.95).cumsum()]
    i,j=np.where(tau[None,512:1441]-tau[512:1441,None]>=32)
    i+=512;j+=512
    for w,r in zip((8,4,2,1),range(4,24,5)):
        err=[]
        for l in (r,r+2):
            p,q=[-np.unwrap(np.angle(s[:,l]+1j*s[:,l+1])) for s in [a,b]]
            age=PchipInterpolator(p,t,extrapolate=False)(q)
            err.append(((age[j]-age[i])/(tau[j]-tau[i])-1)*1e6)
        e,f=err
        g=np.abs([e,f,f-e])
        print(h,k,w,np.max(g,axis=1),np.any(g>500,axis=0).sum())
