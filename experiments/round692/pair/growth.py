import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
def get(tag,dt):
    raw=[Path(f'{tag}_{eps}_{dt}.raw') for eps in [.002,-.002]]
    if all(p.exists() and p.stat().st_size==200001*14*8 for p in raw):
        f,g=[np.fromfile(p,'d').reshape(-1,14) for p in raw]
        t=np.arange(len(f))*2
        a=(f[:,2]+1j*f[:,3]+g[:,2]+1j*g[:,3])/2
        y=(f-g)/2
        z=y[:,::2]+1j*y[:,1::2]
        np.savez_compressed(f'{tag}_{dt}.npz',a=a.astype('complex64'),z=z[:,:6].astype('complex64'))
    d=np.load(f'{tag}_{dt}.npz')
    return np.arange(len(d['a']))*2,d['a'].astype(complex),d['z'].astype(complex)
def fit(t,x,w,width):
    xx=x*np.hanning(len(t));tt=t-t[0]
    def coef(v):return xx@np.exp(-1j*tt*v)*2/len(t)
    def loss(v):return -abs(coef(v))
    grid=np.linspace(w-width,w+width,121)
    v=grid[np.argmin([loss(g) for g in grid])]
    step=grid[1]-grid[0]
    v=minimize_scalar(loss,bounds=(v-step,v+step),method='bounded',options={'xatol':1.e-13}).x
    return v,coef(v)
def stats(tag,dt):
    t,a,z=get(tag,dt)
    w0,pole=(.405882,.811105) if tag=='b' else (.406743,.81286)
    out=[]
    for start in range(40000,400000,20000):
        m=(t>=start)&(t<start+20000)
        u=t[m]
        w,A=fit(u,a[m],w0,.0005)
        v,B=fit(u,z[m,1],w0-pole,.0005)
        nu=2*w+v
        xx=np.hanning(len(u))*np.exp(-1j*(u-u[0])*nu)*2/len(u)
        R,S=xx@z[m,2],xx@z[m,4]
        out.append([start+10000,w,v,nu,abs(A),abs(B),abs(R),abs(S),np.angle(R/S)])
    M=np.array(out)
    np.savetxt(f'{tag}_{dt}.txt',M)
    def slope(c):
        x=np.log(M[:,c])
        p=np.polyfit(M[:,0],x,1)
        return [p[0]*1.e6,np.std(x-np.polyval(p,M[:,0]))]
    print(tag,dt,'mean',M[:,1:].mean(0),'start/end B',M[0,5],M[-1,5],'rate B',slope(5),'R',slope(6),'R/B',np.median(M[:,6]/M[:,5]))
if __name__=='__main__':
 for DT in [.1,.05]:
    for tag in ['b','s']:
        try:stats(tag,DT)
        except FileNotFoundError:pass
