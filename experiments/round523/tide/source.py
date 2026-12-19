from point import *
def simsource(D,tag,M=9,h=2,dt=.05):
    Q=charge(tag)
    name={'a':'0.394591845','c':'0.38798','d':'0.3894'}[tag]
    f=np.load('../../round488/array/native_'+name+'_4.npz')
    r=h*np.arange(round(1500/h)+2)
    scale=1-B/D
    g=r*scale
    X=CubicSpline(f['r'],f['X']-1);P=CubicSpline(f['r'],f['P'])
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    m=g>X.x[-1]
    U[m]=-Q/r[m,None,None];V[m]=0
    ell=np.arange(M)
    x,wg=np.polynomial.legendre.leggauss(2*M-1)
    mat=eval_legendre(ell[None,:],x[:,None])
    mat2=mat*wg[:,None]*(2*ell[None,:]+1)/2
    init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
    ts,gr=paths(D,Q)
    path=-gr[:,0,:2].copy()
    path[:,0]+=D
    spline=CubicSpline(ts,path)
    inertial.orbit=lambda *args:spline
    wave=force(r,D,B,M)
    cmd=['./source',str(h),str(dt),str(scale),str(M)]
    buf=init+ell.astype('i').tobytes()+wave.tobytes()
    y=np.frombuffer(subprocess.check_output(cmd,input=buf)).reshape(1101,-1,M,11)
    return y[:,:,:,10]
def compute(D,tag,M=9,h=2,dt=.05):
    y=simsource(D,tag,M,h,dt)
    q=charge(tag)
    z=np.load(f'point_{tag}_{D}_9_2_0.05.npz')
    pos=(D-z['x'][tw])/h
    coords=np.array([tw,pos])
    val=np.stack([map_coordinates(y[:,:,i],coords,order=3) for i in range(M)],axis=1)
    change=1e6*w@(val.sum(axis=1)-z['incoming'])
    print('tag D M h dt change deltas',tag,D,M,h,dt,change,1e6*w@val,flush=True)
    np.savez_compressed(f'source_{tag}_{D}_{M}_{h}_{dt}.npz',val=val)
if __name__=='__main__':
    for tag,D in [('a',220),('d',300),('c',220)]:compute(D,tag)
