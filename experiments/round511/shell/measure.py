from score import *
from scipy.ndimage import map_coordinates
from scipy.special import roots_legendre
import sys
p,D,j,kind,h,dt,T=sys.argv[1:]
job=p,int(D),int(j),kind,float(h) if '.' in h else int(h),float(dt),int(T)
h=float(h)
b=name(job)
S=np.load('scratch.npy')
q=np.load(b)
rawref=Path('../r504')/b
check=np.max(abs(q['W']-np.load(rawref)['W'])) if rawref.exists() else np.nan
a={'check':check}
if kind=='rest':
    c=q['W'][:,np.argmin(abs(q['z'])),0]
    a['rest']=np.unwrap(np.angle(c))
S=np.concatenate([S[:,6:0:-1,:],S],axis=1)
from scipy.ndimage import spline_filter1d
S=spline_filter1d(spline_filter1d(spline_filter1d(S,axis=1,order=3),axis=2,order=3),axis=0,order=3)
time=np.arange(900,1101)
rr=np.arange(48,119)
use=np.arange(52,115,4)
for i in range(1 if kind=='rest' else 2):
    if kind=='rest':X=np.zeros(len(time))
    else:
        x,v,phi,amp,grad=observe(job,2*i-1,40)
        a['v'+str(i)]=v[time];a['phi'+str(i)]=phi[time]
        X=x[time]
    a['x'+str(i)]=X
    for N in [16,32,64]:
        u,w=roots_legendre(N)
        R=rr[:,None]
        Y=6+R*np.sqrt(1-u*u)/h
        Z=X[:,None,None]/h+R*u/h+S.shape[-1]//2
        mean=np.empty((len(time),len(rr)))
        # fixed target x(T). derivative at t=T-r requires t=T-r+2s at shell r+s.
        for s in [-4,-2,-1,1,2,4]:
            tt=time[:,None,None]-R+2*s-760
            assert tt.min()>=0 and tt.max()<len(S)
            coord=np.array(np.broadcast_arrays(tt,Y,Z))
            m=map_coordinates(S,coord[:, :,use+s-48],order=3,prefilter=False)@(w*.5)
            a[f'm{i}_{N}_{s}']=m
np.savez_compressed('s'+b,**a)
print('replay',check,flush=True)
