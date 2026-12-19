import numpy as np
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
def calc(path):
 data=np.fromfile(path).reshape(-1,2,801)
 dt=.25
 r=np.arange(801)
 t=np.arange(len(data))*dt
 y=data[:,1,:]
 with open('init.bin','rb') as f:
    f.seek(625*4)
    seed=np.fromfile(f).reshape(2,2,125).mean(axis=-1)
 p=-4*np.pi*r*(seed[0,1]*np.exp(-r*r/9800)+seed[1,1]*np.exp(-r*r/288))
 if path=='expanded.bin':
    phase=.1*r*r/140
    v0=-4*np.pi*r*(seed[0,0]*np.exp(-r*r/9800)+seed[1,0]*np.exp(-r*r/288))
    p=p*np.cos(phase)+.41562694*v0*np.sin(phase)
 s=4*np.pi*data[:,0,:]/np.maximum(1,r)
 drag=.5*np.maximum(0,(r-400)/400)**3
 # gamma from (1±dt gamma/2): sigma=.25dt phi^3
 acc=s-np.gradient(y,dt,axis=0)*drag
 print(path,'source dimensions',data.shape)
 for radius in [60,120,180]:
    times=np.arange(0,1500,2)
    idx=4*times
    # zero extension at origin, Duhamel on a half line
    def sol(a,grid):
        rr=np.arange(0,801,grid);nr=len(rr)
        b=cumulative_trapezoid(a[:,rr],dx=dt,axis=0,initial=0.)
        lo=np.maximum(0,idx[:,None]-4*(radius+rr))
        hi=np.maximum(0,idx[:,None]-4*abs(radius-rr))
        term=(b[hi,np.arange(nr)]-b[lo,np.arange(nr)])
        return .5*np.trapezoid(term,dx=grid,axis=1)
    xx=np.arange(-800,801)
    odd=lambda z:np.sign(xx)*z[abs(xx)]
    f=odd(y[0]);q=cumulative_trapezoid(odd(p),dx=1,initial=0)
    def take(z):return np.interp(radius+times,xx,z),np.interp(radius-times,xx,z)
    fi,fo=take(f);pi,po=take(q)
    init=.5*(fi+fo+pi-po)
    pred=init+sol(s,1)
    adj=init+sol(acc,1)
    coarse=init+sol(s,2)
    target=y[idx,radius]
    for a,b in [(0,200),(200,400-radius),(400-radius,800-radius),(800-radius,1500)]:
        j=(times>=a)&(times<b)
        rms=lambda z:np.sqrt(np.mean(z[j]**2))
        print(radius,a,b,'rms actual, causal raw prediction error, drag-adjusted error, coarser quadrature error',*[round(v,6) for v in [rms(target),rms(pred-target),rms(adj-target),rms(coarse-target)]])
for p in ['inward.bin','expanded.bin']:calc(p)
