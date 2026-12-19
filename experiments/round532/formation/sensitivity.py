from score import *
from fixed import adjust
for k in range(221,225):
    for folder in ['test','half']:
        y=np.load(folder+'/random'+str(k)+'.npz')['y']
        u,a=fields(y,1)
        train=y[(y[:,0]>=10000)&(y[:,0]<12000)]
        w=adjust('central',train[:,14].mean())
        i0=np.flatnonzero(u<12000)[-1]
        idx=np.flatnonzero((u>=12000)&(u<14000))
        v=rate(u[idx])
        gate=next(row(y,1,12000,2000))['gate']
        def metric(f):
            peak=np.max(np.abs((u[idx]-u[i0])*f-2*np.pi*(idx-i0)))
            err=np.abs(f/v-1)
            return [err*1e6,peak,int(peak<1 and err<.001 and gate)]
        print(k,folder,*['%.8g'%z for z in [w,v,*metric(w),*metric(w-.03*w**3/24 if folder=='half' else w)]])
