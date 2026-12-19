from cal import predict
import numpy as np, subprocess,sys,time
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from pathlib import Path
def run(delays,S,w,D,v,h,dt,L,T,validate=False,style='base'):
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
    edge=src['r'][-1]
    mask=r>edge
    X[0,:,:,mask]=(src['X'][-1].mean()-1)*edge/r[mask,None,None]
    X[1,:,:,mask]=0.
    if validate:
        phi=np.exp(1j*w*v/(1-v**2)**.5*z[None,:]*np.array([0,-2,1,-1,2])[:,None])
        X=np.fft.ifft(np.fft.fft(X,axis=2)*phi[:,None,:],axis=2).real
    raw=subprocess.check_output(['./meas' if style=='cal' else './quiet',*map(str,(h,dt,R,Z,D,predict(w,50 if style=="cal" else 90)[2]*v/np.sqrt(1-v*v),T,0,S,v,*delays))],input=X.tobytes())
    ub=np.frombuffer(raw,dtype=float);m=10*(round(T*2)+1);mom=ub[-m:].reshape(-1,10)*2*np.pi*h**3/25;A=ub[:-m].reshape(-1,5,5,Z)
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

    from read import lookup
    names=['track','e150','e100','peak','cent','origin']
    coords=[mom[:,1]/mom[:,0],mom[:,7]/mom[:,6],mom[:,9]/mom[:,8],np.array(peaks),cent,cent*0]
    traj={}
    for key,pos in zip(names,coords):
        traj[key]=pos
        traj['W'+key]=lookup(z,W[:,:,0],pos)
    np.savez_compressed(name,t=np.arange(len(I))*.5,mom=mom,width=width,w=w,D=D,v=v,h=h,dt=dt,L=L,**traj)
from design import quiet,control
def panel(w,h,dt,L,v=.04,D=80,S=120,tests=None):
    T=1255+2*S+D+2100
    for style,delays in ([('rest',[]),('quiet',quiet),('control',control)] if tests is None else tests):
        a=time.time();run(delays,S,w,D,v if delays else 0,h,dt,L,T,style=style)
        print(style,w,h,dt,L,v,D,time.time()-a,flush=True)
if __name__=='__main__':
    w=float(sys.argv[1]);panel(w,1,.05,500)
    if len(sys.argv)>2:panel(w,1,.025,700)
