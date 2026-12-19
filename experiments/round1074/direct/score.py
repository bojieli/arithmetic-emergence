import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from pathlib import Path
sys.path.insert(0,'../../round1030/moving')
from apply import demod,c,record,phase
q='p'if Path('plus_p200_.04_720_2.npy').exists()else 'm'
base=Path('../../round990/offset'if q=='p'else '../../round1046/mixed')
tags=['rest','plus','minus']
t=np.arange(721)
u=t[480:681]
paths=np.load('paths.npz')
X=[];V=[];D=[]
def overlap(x):
    z=x.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
    return np.r_[0,np.cumsum(np.angle(np.sum(z[1:]*z[:-1].conj(),axis=1)))]
for tag in tags:
    f=f'{tag}_{q}200_.04_720_2'
    z=np.load(f+'.npy')
    old=np.load(base/(f+'.npy'))
    rec=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,1]
    xy=paths[tag]/c
    p=overlap(z[:,1])
    e=np.array([abs(z[:,:2]-old).max(),abs(rec-np.loadtxt(base/(f+'.txt')).reshape(-1,2,3,10)[:,0,1]).max(),abs(rec[:,6]-p).max(),abs(demod(rec[:,3]/c,p)[0][u]-xy[0,u]).max()])
    print(tag,'max deviations fields,record,overlap,path',e)
    assert np.max(e)<1.e-6 and np.isfinite(z).all()and z.shape==(721,5,125)
    X.append(z)
    D.append(xy)
    V.append(np.polyfit(u,xy[0,u],1)[0])
X=np.array(X);D=np.array(D);V=np.array(V)
pred=1.e6*(np.sqrt((1-V[1:]**2)/(1-V[0]**2))-1)
def parity(A):return np.array([.5*(A[0]-A[1]),.5*(A[0]+A[1])])
print('v rest + -',V,'pred',pred,'odd/even',parity(pred))
def read(a,z):
    b=phase(a)
    assert np.diff(b).min()>0
    def calc(fun):return CubicSpline(fun(a),t,extrapolate=False)(fun(z))-t
    y,H,_=record(a,z,np.zeros(len(t)),t)
    assert np.diff(y+.046*H[:,2]).min()>0
    return 1e6*np.stack([calc(overlap),calc(phase),y-t+.046*H[:,2],y-t],axis=1)
def rms(a):return np.mean(a*a,axis=0)**.5
def evals():
    Z=np.array([[read(X[0,:,k],X[i,:,k])for k in range(5)]for i in [1,2]])
    assert np.isfinite(Z[:,:,u]).all()
    for k in [1,2,3,4,0]:
        U=Z[:,k][:,u]
        rates=np.array([np.polyfit(u,v,1)for v in U])
        residual=rates[:,0]-pred[:,None]
        fluct=U-rates[:,None,0,:]*u[None,:,None]-rates[:,None,1,:]
        print('center',k,'residual odd/even',parity(residual).round(5),'jitter +/-',np.array([rms(v)for v in fluct]).round(2),'pooled',rms(fluct.reshape(-1,4)).round(2))
        print('residual +/-',residual.round(5),'mean shift +/-',U.mean(1).round(2))
    return Z
Z=evals()
def mechanism():
    v=savgol_filter(D[:,0],45,4,deriv=1,axis=1)
    old=D[:,2]
    grads=[]
    for j,tag in enumerate(tags):
        z=X[j]
        w=np.mean(np.diff(phase(X[0,:,2])))
        gradient=(phase(z[:,4])-phase(z[:,2]))*c/(.04*w)
        print('offset gradient',tag,'mean, -mean v, rms mismatch',np.round([gradient[u].mean(),-v[j,u].mean(),rms(gradient[u]+v[j,u])],6))
        grads.append(gradient)
    for k in [2,3]:
        new=D[:,k-2]
        wobble=old-new
        def contrast(y):return (y[1:]-y[0])[:,u]*1e6
        term=contrast(v*wobble)
        g=contrast(-np.array(grads)*wobble)
        m=(Z[:,k]-Z[:,1])[:,u,1]
        print('projection delta',k,'RMS actual, velocity times displacement, mismatch, correlation, offset prediction mismatch',np.round([np.mean(m*m)**.5,np.mean(term*term)**.5,np.mean((term-m)**2)**.5,np.corrcoef(term.ravel(),m.ravel())[0,1],np.mean((g-m)**2)**.5],4))
        print('shift slope odd/even observed, velocity model, offset model',np.round(np.array([parity(np.polyfit(u,y.T,1)[0]) for y in [m,term,g]]),5))
        for i in [1,k]:
            zz=Z[:,i][:,u,:3]
            lag=zz-zz.mean(1,keepdims=True)-pred[:,None,None]*(u-u.mean())[None,:,None]
            print('RMS after removing lab rate and mean',i,rms(lag.reshape(-1,3)).round(2))
    for k in [1,2,3]:
        for tt in [u[:101],u[100:]]:
            res=np.array([np.polyfit(tt,z[tt],1)[0] for z in Z[:,k]])-pred[:,None]
            print(k,tt[0],tt[-1],'odd using full window velocities',parity(res)[0].round(3))
mechanism()
