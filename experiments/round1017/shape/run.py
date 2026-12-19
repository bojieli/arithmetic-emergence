import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
import sys
sys.path.insert(0,'../../round939/scale')
from read import mode,features,tags
def train(q):
    v=tags[q]
    for group,f in [('s1',f'981/isotropic/states_{v}_1.0_0.04'),('s2',f'982/stretch/states_2_{v}_1.0_0.04'),('s3',f'982/stretch/states_3_{v}_1.0_0.04'),('stripped',f'999/common/states_1_{v}_1.0_0.0625'),('loaded',f'1002/restore/loaded_{q}_0.0625')]:
        z=np.load('../../round'+f+'.npz')
        yield group,z['0.0'],z['1.0'],z['-1.0']
    ref=np.load(f'../../round982/stretch/states_3_{v}_1.0_0.04.npz')['0.0']
    for k in range(3):
        z=np.load(f'../../round989/adversarial/states_{k}_{v}_1.0_0.04.npz')
        yield 'd'+str(k),ref,z['1.0'],z['-1.0']
def phase(y):
    z=mode(y,2)
    return np.unwrap(np.angle(z@z[0].conj()))
def ref(a):
    p=phase(a)
    f=np.column_stack([features(a)[:,1:],a.mean(1)])
    return p,np.column_stack([np.arange(len(a)),f])
def emit(z,r):
    p=phase(z)
    # local 16-knot interpolation on independent isolation
    x,y=r
    j=np.searchsorted(x,p).clip(8,len(x)-8)
    ix=j[:,None]+np.arange(-8,8)
    xi=x[ix]
    w=xi[:,:,None]-xi[:,None,:]
    k=np.arange(16);w[:,k,k]=1
    A=(p[:,None]-xi)[:,None,:]/w;A[:,k,k]=1
    f=np.einsum('ij,ijk->ik',np.prod(A,axis=2),y[ix])
    g=np.column_stack([features(z)[:,1:],z.mean(1)])-f[:,1:]
    assert np.diff(f[:,0]).min()>0
    return f[:,0],g
def record(a,p,m):
    r=ref(a)
    y,x=map(np.array,zip(*[emit(z,r) for z in [p,m]]))
    return y,x
late=slice(-89,-8)
def projection(X,e):
    z=X[:,late,:5]
    u=z.mean(0).ravel()
    v=((z[0]-z[1])/2).ravel()
    w=u-v*((u@v)/(v@v))
    gain=abs(e)/np.linalg.norm(w)
    return [np.linalg.norm(i)*1e6 for i in [z[0],z[1],v,u,w]]+[gain*1e-7,1.e2/gain]
if __name__=='__main__':
    print('q group n raw even shift, L2 norm x+ x- odd even evenperp (features x1e6), estimator microtime SD at 1e-7, sigma for 100 microtime')
    for q in 'lmp':
        for key,a,p,m in train(q):
            y,x=record(a,p,m)
            e=(y.mean(0)-np.arange(len(a)))[late].mean()*1e6
            print(q,key,len(a),np.array([e,*projection(x,e)]).round(8))
