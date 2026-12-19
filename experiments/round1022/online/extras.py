from online import *
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from collections import defaultdict
from run import phase
def remap(a,t):
    j=np.searchsorted(np.arange(len(a)),t).clip(8,len(a)-8)
    ix=j[:,None]+np.arange(-8,8)
    w=ix[:,:,None]-ix[:,None,:]
    k=np.arange(16);w[:,k,k]=1
    A=(t[:,None]-ix)[:,None,:]/w;A[:,k,k]=1
    return np.einsum('ij,ijk->ik',np.prod(A,axis=2),a[ix])
def integral(u,t,frame):
    v=cumulative_trapezoid(u,t,axis=0,initial=0)
    return np.mean(v[(frame>=2096)&(frame<=2176)],axis=0)*1e6
def rms(x):
    return np.mean(np.array(x)**2,axis=0)**.5
def score():
    cases=defaultdict(list)
    src=Path('../../round1008/joint')
    b=np.load(src/'drive.npz')['b'][:2185]*E
    for q in 'lp':
        for hold in ['loaded','stripped']:
            a=np.load(src/f'{hold}_{q}_0.0625.npz')
            r=ref(a['0.0'])
            for sign in (1.,-1.):
                z=a[str(sign)]
                for seed in range(10):
                    rng=np.random.default_rng(seed+380)
                    x=np.r_[0,np.cumsum(rng.uniform(.5,5.5,1100))]
                    t=x[x<2184]
                    u=remap(z,t)
                    truth=remap(b[:,None]*sign,t).ravel()
                    for noise in [0,1.e-7,1.e-6,1.e-5,1.e-4]:
                        v=u+noise*rng.normal(size=u.shape)
                        est=online(q,v,r)[:,0]
                        err=(est-truth)/E*100
                        cases[hold,noise].append([rms(err),np.percentile(abs(err),99),max(abs(err))])
                for name in ['dense','random','coherent','5']:
                    ix=indices(len(z),name,1023)
                    y,x=local(z[ix],r)
                    target=b[ix]*sign
                    est=online(q,z[ix],r)[:,0]
                    # nominal point-clock dA=(1+b)dt. Form own inverse time proxy dA/(1+hat b)
                    u=np.stack([target,est,est/(1+est),np.ones_like(y)/(1+est)],axis=1)
                    nominal=integral(u[:,:2],ix,ix)
                    internal=integral(u[:,:3],y,ix)
                    pred=np.mean((y-ix)[(ix>=2096)&(ix<=2176)])*1e6
                    print('late',q,hold,sign,name,'known time true and estimated, internal true estimated and corrected integral, observed age',nominal.round(2),internal.round(2),round(pred,2))
    for k,z in cases.items():print('fractional',*k,'mean rms p99 max; worst rms p99 max',np.mean(z,0).round(4),np.max(z,0).round(4))
if __name__=='__main__':score()
