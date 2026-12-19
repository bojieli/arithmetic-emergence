from incident import *
def test(D,h,dt,cut,drive=None,ell=2,drift=False,double=2,record=False,prefix=''):
    r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
    scale=1-double*A/D
    g=r*scale
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    m=g>X.x[-1]
    U[m]=-B/r[m,None,None];V[m]=0
    init=(np.array([U,V])*r[None,:,None,None]).tobytes()
    q=-2*A/D**3
    if drive is not None:
        q=0.
        buf=drive(r,t,D,ell,double)
        if drift:buf=np.stack([buf,inc(D,r,t,0)[0]],axis=1)
        init+=buf.tobytes()
    y=np.frombuffer(subprocess.check_output(['./quad',str(h),str(dt),str(scale),str(q),str(cut),str(ell)]+(['back'] if drift else [])+(['rec'] if record else []),input=init)).reshape(1101,-1,5)
    z=y@np.exp(4j*np.pi*np.arange(5)/5)
    if record:
        ratio=z[:,3::2]/z[:,2::2]
        np.savez_compressed(f'pred_{prefix}{D}_{h}_{dt}_{ell}.npz',ratio=ratio,phase=z[:,1]/z[:,0])
        for t in [400,800,1000]:
            print(D,h,dt,ell,t,'Wl/W0',ratio[t])
    d=z[:,1]/z[:,0]
    T=np.arange(1101)
    def slope(a,l):return np.polyfit(T[l:l+201],a[l:l+201],1)[0]
    print('D h dt cut max perturbation and shift ppm',D,h,dt,cut,max(abs(d)),*[1e6*slope(d.imag,l)/slope(np.unwrap(np.angle(z[:,0])),l) for l in [100,300,500,700,900]],flush=True)
if __name__=='__main__':
    for args in [(220,2,.1,140),(220,2,.1,100),(220,2,.1,200),(220,2,.1,350),(260,2,.1,140),(220,2,.05,140),(220,1,.1,140)]:
        test(*args)
