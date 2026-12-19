import numpy as np, subprocess,sys,time
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from pathlib import Path
def run(w,D,v,h,dt,L,T,validate=False,style='base'):
    name=f'{style}_{w}_{D}_{v}_{h}_{dt}_{L}_{T}.npz'
    if Path(name).is_file():return
    n=round(L/h)
    R=n+1
    if validate:n=round(120/h)
    Z=2*n+1
    z=(np.arange(Z)-n)*h
    src=np.load(f'native_{w}_4.npz')
    V=CubicSpline(src['r'],np.stack([src['X']-1,src['P']],axis=1),axis=0)
    r=np.hypot(z,np.arange(R)[:,None]*h)
    X=V(r.clip(max=src['r'][-1])).transpose(2,3,4,0,1)
    if validate:
        phi=np.exp(1j*w*v/(1-v**2)**.5*z[None,:]*np.array([0,-2,1,-1,2])[:,None])
        X=np.fft.ifft(np.fft.fft(X,axis=2)*phi[:,None,:],axis=2).real
    raw=subprocess.check_output(['./meas',*map(str,(h,dt,R,Z,D,0 if validate else .16*v,T))],input=X.tobytes())
    ub=np.frombuffer(raw,dtype=float);m=6*(round(T*2)+1);mom=ub[-m:].reshape(-1,6)*2*np.pi*h**3/25;A=ub[:-m].reshape(-1,5,5,Z)
    W=(A.transpose(0,3,1,2)@np.exp(4j*np.pi*np.arange(5)/5))
    del X
    if validate:np.savez_compressed(name,z=z,W=W);return
    mask=abs(z)<100
    I=(abs(W)**2).sum(axis=2)
    cent=I[:,mask]@z[mask]/I[:,mask].sum(1)
    width=np.sqrt(I[:,mask]@z[mask]**2/I[:,mask].sum(1)-cent**2)
    peaks=[]
    for row in I:
        k=np.argmax(row)
        assert 4<=k<len(z)-4 and abs(z[k])<90
        s=CubicSpline(z[k-4:k+5],-row[k-4:k+5])
        peaks.append(minimize_scalar(s,bounds=(z[k-1],z[k+1]),method='bounded').x)
    span=abs(z)<50
    np.savez_compressed(name,mom=mom,track=mom[:,1]/mom[:,0],t=np.arange(len(I))*.5,z=z[span],W=W[:,span,0],cent=cent,width=width,peak=peaks,w=w,D=D,v=v,h=h,dt=dt,L=L,Y=A.mean((1,2))[:,span])
if __name__=='__main__':
 w=float(sys.argv[1])
 if sys.argv[2]=='check':
    for v in (0,.04):run(w,0,v,.75,.025,100,60,True,'check2')
 else:
    for h,dt,L in [(1,.05,280),(1,.025,280),(.75,.025,280),(1,.05,340),(.5,.025,280)]:
        for v,D in [(0,0)]+[(v,D) for v in [.04,.08] for D in [0,40,120]]:
            start=time.time();run(w,D,v,h,dt,L,240)
            print(w,h,dt,L,v,D,time.time()-start,flush=True)
