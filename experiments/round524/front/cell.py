import os
from summary import *
def trace2(h,r,L=200,dt=.1):
    path=Path('traces')/f'local_{h}_{r}_{L}_{dt}.npz'
    if path.exists() and not os.getenv("R524_REBUILD"):
        a=np.load(path)
        return a['x'],a['t'],a['y']
    N=int(10*np.ceil(L/h/10))
    q=2*np.pi*np.arange(1+N//2)/N
    om,power,phi=band(q,h,r,'y')
    mw=grad(q,h)+sym(q)
    # Keep all observable bands. Reflection symmetry gives a real even transfer.
    uses=power>1e-20
    A=om[uses]
    iy=np.where(uses)[0]
    freq=np.sqrt(A[:,None]**2+mw[None,:])
    t=np.arange(0,100+dt*.5,dt)
    scale=np.full_like(q,2/(N*h));scale[[0,-1]]*=.5
    dist=np.array([20,60])
    ids=np.rint(dist/h/5)*5
    dia=np.rint(ids/np.sqrt(2)/5)*5
    coords=np.array([[i,0]for i in ids]+[[0,i]for i in ids]+[[i,i]for i in dia])
    x=np.linalg.norm(coords,axis=1)*h
    amp=scale[iy]*power[uses]
    yq=np.cos(q[iy,None]*coords[None,:,0])*amp[:,None]
    wq=np.cos(q[:,None]*coords[None,:,1])*scale[:,None]
    out=np.empty((len(t),6))
    w=2*np.cos(freq*dt)
    for start in range(0,len(t),250):
        s=t[start]
        prev=(s-dt)*np.sinc(freq*(s-dt)/np.pi)
        cur=s*np.sinc(freq*s/np.pi)
        for k in range(start,min(len(t),start+250)):
            out[k]=((cur@wq)*yq).sum(0)
            np.subtract(np.multiply(w,cur),prev,out=prev)
            prev,cur=cur,prev
    np.savez_compressed(path,t=t,x=x,y=out)
    return x,t,out
def score(h,r,L=200,dt=.1):
    x,t,y=trace2(h,r,L,dt)
    tt=np.full((5,6),np.nan)
    for z,thresh in enumerate([1e-3,1e-4,1e-5,1e-6,1e-7]):
        for u,v in enumerate(abs(y).T):
            ids=np.flatnonzero(v>=thresh)
            if len(ids):
                k=ids[0]
                tt[z,u]=t[k-1]+dt*(thresh-v[k-1])/(v[k]-v[k-1])
    v=(x[1::2]-x[::2])/(tt[:,1::2]-tt[:,::2])
    print(h,r,L,dt,'x',x,'peak',abs(y).max(0),flush=True)
    for name,vv in zip(['y','w','diag'],v.T):print(name,' '.join('%.6g'%a for a in vv),flush=True)
    return tt
if __name__=='__main__':
    for h in [.5,.25]:
        for r in range(3):score(h,r)
    a=score(.5,2,dt=.05);b=score(.5,2,L=300);c=score(.5,2)
    print('sampling and period max errors',np.nanmax(abs(a-c)),np.nanmax(abs(b-c)))
