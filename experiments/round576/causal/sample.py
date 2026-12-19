from infer import *
from scipy.interpolate import CubicSpline
from scipy.signal import hilbert
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(57601)
def measure(t,y):
    env=gaussian_filter1d(abs(hilbert(y)),8,axis=1)
    gate=(env>.03*env.max(axis=1)[:,None])
    power=(gate*y*y).sum(1)
    delay=(gate*y*y*t).sum(1)/power
    # centered second differences for frequency
    d=np.gradient(y,t,axis=1,edge_order=2)
    omega=np.sqrt((gate*d*d).sum(1)/power)
    return delay.reshape(1,3,3,6),omega.reshape(1,3,3,6)
def raw(spline,scale):
    # retain each receiver's own regular grid, ascending in local clock
    t=np.arange(rng.uniform(.002,.024),81.99*abs(scale),.025)
    if scale<0:t=t[::-1]
    x=spline(t/abs(scale))
    return measure(t*np.sign(scale),x+rng.normal(size=x.shape)*1e-6)
def fitlag(lag,freq):
    x=freq**-2;y=lag**-2
    av=lambda q:q.mean(-1,keepdims=True)
    slope=av((x-av(x))*(y-av(y)))/av((x-av(x))**2)
    intercept=av(y)-slope*av(x)
    return np.sqrt(intercept[:,:,1:,0]/intercept[:,:,:1,0])
def trials():
    splines=[CubicSpline(np.arange(3281)*.025,np.fromfile(f'long{d}.bin').reshape(54,-1),axis=1) for d in [24,32]]
    for _ in range(32):
        a,b=rng.choice([-1,1],size=2)*rng.uniform(.5,2,2)
        oa,ob=rng.uniform(-200,200,2)
        res=[]
        for spline in splines:
            da,fa=raw(spline,a);db,fb=raw(spline,b)
            ta=np.arange(54).reshape(1,3,3,6)*220+rng.uniform(0,10,(1,3,3,6))+500
            tb=ta+rng.uniform(90,120,ta.shape)
            first=np.array([[10.,13500.]])
            # repeat a single unchanged emission per medium; only slope enters
            repa=a*first+oa
            repb=b*first+ob+db[0,0,0,0]+rng.normal(0,.01,(1,2))
            stamps=(repa,repb,a*ta+oa,b*ta+ob+db,b*tb+ob,a*tb+oa+da,fa,fb)
            est,d,f,s=recover(stamps)
            res.append((est,d,f))
        delay=np.array([0,2,2])[None,None,:,None]*abs(a)
        u,v=res
        yield np.stack([u[0],v[0],fitlag(v[1]+delay,v[2]),fitlag((v[1]+delay)-(u[1]+delay),(v[2]+u[2])/2)])
rows=np.concatenate(list(trials()),axis=1)
for label,r in zip(['24','32','biased','diff'],rows):
    print(label,'median',np.median(r,axis=0),'p95',np.percentile(abs(r-truth[:,1:]),95,axis=0))
    print('common controls pass',np.sum(np.all(abs(r[:,:2]-1)<.02,axis=2),axis=0),'split',np.sum(np.all(abs(r[:,2]-1)>.05,axis=1)))
np.save('sample.npy',rows)
