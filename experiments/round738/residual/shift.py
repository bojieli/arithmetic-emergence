from pathlib import Path
import sys,csv,numpy as np
from scipy.optimize import brentq
from functools import lru_cache
sys.path.insert(0,'../../round735/local')
from read import packet,read,mass,c,gates,follow,rest,local,dt,q,L,n
def load():
    records={}
    for path in Path('../../round732/amplitude').glob('data[0-3]/*.dat'):
        m,k,h,kap,w,ratio,A=map(float,path.stem.split('_'))
        z=np.fromfile(path,np.complex128).reshape(81,n)
        records[int(m),int(k),h,A,kap>0]=z*(1e-5/A)
    assert len(records)==64
    return records
def readmode(z,mode,r):
    if mode=='centroid':return (*read(z)[:2],'ok',0)
    if mode=='follow':return follow(z,True)
    return gates(z,True) if r else rest(z,True)
@lru_cache(maxsize=512)
def weak(k,kap):
    return packet(k,kap,5.5/mass[k])
def match(k,v,mode):
    kap=1.6*mass[k]
    def diff(r):
        val=readmode(weak(k,r),mode,True)
        return val[0]-v if val[2]=='ok' else np.nan
    try:
        x=brentq(diff,kap*.86,kap*1.14,xtol=1.e-10)
        if abs(diff(x))>1e-6:return np.nan,np.nan
        return x,readmode(weak(k,x),mode,True)[1]
    except ValueError:return np.nan,np.nan
def centroid(z):
    w=abs(z)**2
    return L/(2*np.pi)*np.unwrap(np.angle(w@np.exp(2j*np.pi*np.arange(n)/n)*(-1)))
def phase(z,x):
    vals=(np.fft.fft(z,axis=1)*np.exp(1j*np.outer(x+L/2,q))).mean(1)
    return np.unwrap(np.angle(vals))
def series(u,b,i,j):
    x=centroid(u)
    xr=centroid(b)
    return np.array([(a[j]-a[i])/((j-i)*dt) for a in (x,phase(u,x),phase(u,xr),phase(b,x),phase(b,xr),xr)])
def run():
    d=load()
    with open('shift.csv','w') as f,open('paths.csv','w') as g:
        out=csv.writer(f);pout=csv.writer(g)
        out.writerow('m k h amp mode status speed motion rest ratio v0 f0 g0 ratio0 dv delta moving resting kinematic leftover rematched_k rematched_shift rematched_resid'.split())
        pout.writerow('m k h amp frame speed motion rest weak_v weak_motion weak_rest delta path moving_same_path rest_shift weakpath_delta interaction'.split())
        for m,k,h,A,r in sorted(d):
            if not r:continue
            w=weak(k,1.6*mass[k]);s=weak(k,0.)
            z=d[m,k,h,A,True];y=d[m,k,h,A,False]
            for mode in ('centroid','follow','gates'):
                v,freq,status,_=readmode(z,mode,True)
                _,g0,status0,_=readmode(y,mode,False)
                v0,f0,*_=readmode(w,mode,True)
                _,ref,*_=readmode(s,mode,False)
                ratio=freq/g0;target=f0/ref
                geom=lambda v:np.sqrt(1-(v/c)**2) if abs(v)<c else np.nan
                kin=geom(v)-geom(v0)
                kap,rate=match(k,v,mode)
                out.writerow([m,k,h,A,mode,status if status0=='ok' else status0,v,freq,g0,ratio,v0,f0,ref,target,v-v0,ratio-target,(freq-f0)/ref,freq*(1/g0-1/ref),kin,ratio-target-kin,kap,(rate-f0)/ref,ratio-rate/ref])
            u,b,u0,b0=[local(a,True) for a in (z,w,y,s)]
            for i,j,name in [(1,49,'whole'),(1,25,'early'),(25,49,'late')]:
                v,F,Fr,W,F0,v0=series(u,b,i,j)
                _,G,Gr,U,G0,_=series(u0,b0,i,j)
                delta=F/G-F0/G0
                path=(W-F0)/G0
                same=(F-W)/G0
                denom=F*(1/G-1/G0)
                assert abs(delta-path-same-denom)<1e-11
                pout.writerow([m,k,h,A,name,v,F,G,v0,F0,G0,delta,path,same,denom,Fr/Gr-F0/G0,(F-Fr-W+F0)/G0])
if __name__=='__main__':run()
