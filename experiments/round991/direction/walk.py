from analyze import *
from scipy.interpolate import make_interp_spline
def corrector():
    table=np.load(root/'walk.npz')
    half=int(np.ceil((1.45*720+178)/.04))+4
    bonds=table['T'][table['v'][35000-half:35001+half]]
    chi=np.zeros_like(bonds)
    chi[1:]=np.cumsum(c*c/bonds[:-1]-1,axis=0)
    chi-=chi.mean(0)
    start=half-2500
    return .04*chi[start-300:start+301]
chi=corrector()
def correct(tag,q):
    a=load(tag,q)[:,1]
    raw=summary(tag,q)
    u=raw[:,3]/.04+300
    j=np.floor(u).astype(int)[:,None]+np.arange(-2,4)
    v=chi[j]
    weights=np.ones_like(j,dtype=float)
    for k in range(6):
        for i in range(6):
            if i!=k:weights[:,k]*=(u-j[:,i])/(k-i)
    shift=(weights[:,:,None]*v).sum(1)
    speed=demod(raw[:,3]/c,raw[:,6])[1]
    # Early-time controls need a trajectory only through impulse, so smooth the center with derivative.
    from scipy.signal import savgol_filter
    speed[:450]=savgol_filter(raw[:,3]/c,65,3,deriv=1)[:450]
    time=make_interp_spline(T,a,k=7)(T,1)
    return shift*speed[:,None]/c*time
def diagnose(q):
    i=np.arange(480,681)
    slope=lambda x:np.polyfit(i,x[i],1)[0]
    a=load('rest',q)[:,1]
    da=correct('rest',q)
    for tag in ['plus','minus']:
        z=load(tag,q)[:,1]
        dz=correct(tag,q)
        v=slope(trend(tag,q)-trend('rest',q))
        point=-1e6*v*v/(1+np.sqrt(1-v*v))
        print(q,tag,'v pred',v,point,'phase sensitivity to cell term')
        for f in [0,1,-1]:
            p=a+f*da;x=z+f*dz
            raw,corr,_,shape=intrinsic(x,p,q,1,coeff(q))
            u=local(x,p)
            y=CubicSpline(V.phase(p),T)(V.phase(x))-T
            pp=phase(p,'project');px=phase(x,'project')
            # geometric part of neighboring overlaps exactly
            geo=((V.phase(x)-px)-(V.phase(p)-pp))
            geom=slope(geo)/slope(pp)*1e6
            spatial=x-CubicSpline(T,p)(u+T)
            print(f,'overlap, project, local, corr, geo',np.round(slope(np.stack([y,raw,u,corr],1))*1e6,4),round(geom,5),'RMS mismatch',np.mean(spatial[i]**2)**.5,'shape rms',np.round(np.mean(shape[i]**2,0)**.5*1e6,2))
        print('term rms',np.mean(dz[i]**2)**.5)
if __name__=='__main__':
    for q in sys.argv[1]:diagnose(q)
