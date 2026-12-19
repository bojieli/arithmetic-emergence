from inertial import *
def predict(D,tag,M=9,h=2,dt=.05):
    y=sim(D,charge(tag),M,h,dt)
    state=np.load(f'axis_{tag}_{D}_{M}_{h}_{dt}.npz')
    t=np.arange(400,1081)
    cx=state['x'][t,None,None];v=state['v'][t,None,None];gamma=(1-v*v)**(-.5)
    timegrid=np.arange(1101)
    rate=(state['phi'][-1]-state['phi'][0])/1100
    S=(y[:,:,:,0]+1j*y[:,:,:,5])*np.exp(-1j*rate*timegrid)[:,None,None]
    S=np.concatenate([S[:,6:0:-1,:]*(-1)**np.arange(M),S],axis=1)
    def filt(M):
        for axis in (1,0):M=spline_filter1d(M,axis=axis,order=3)
        return M
    S=filt(S.real)+1j*filt(S.imag)
    R=np.array([20.,40.,60.])[:,None]
    out=dict(t=t,x=cx.ravel(),v=v.ravel())
    u,wg=np.polynomial.legendre.leggauss(48)
    for mode in ('lab','boost'):
        va=v if mode!='lab' else v*0
        ga=gamma if mode!='lab' else v*0+1
        z=cx-ga*R*u
        rr=np.sqrt(z*z+R*R*(1-u*u))
        tt=t[:,None,None]-ga*va*R*u
        coord=np.array(np.broadcast_arrays(tt,6+rr/h))
        obs=0
        for m in range(M):
            obs+=map_coordinates(S[:,:,m],coord,order=3,prefilter=False)*eval_legendre(m,z/rr)
        obs*=np.exp(1j*rate*tt)
        for ell in range(7):out[f'{mode}_{ell}']=obs@(wg*eval_legendre(ell,u)*(ell+.5))
    np.savez_compressed(f'boost_{tag}_{D}_{M}.npz',**out)
if __name__=='__main__':
    for D,tag in [(220,'a'),(220,'c'),(300,'d'),(300,'a')]:
        if not Path(f'axis_{tag}_{D}_9_2_0.05.npz').exists():run(D,tag,9)
        predict(D,tag)
