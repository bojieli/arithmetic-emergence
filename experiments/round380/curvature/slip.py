from analyze import *
def kpath(p,r,m,x):
    raw=np.fromfile(p,'<f4').reshape(421,9,27,5,2).astype(float)
    C=np.exp(-2j*np.pi*np.arange(5)*r/5)/5
    y=(raw[:,0,:,:,0]+1j*raw[:,0,:,:,1]/m)@C
    f=x-np.rint(x)
    def interp(j):
        a=y[:,13+j];b=y[np.arange(len(x)),13+j+np.sign(f).astype(int)]
        return a+(b-a)*abs(f)
    return sm(np.angle(interp(1)*interp(-1).conj())*.5)
if __name__=="__main__":
    for r,path in enumerate(sys.argv[1:],1):
        d=Path(path);m=np.fromfile(d/'profile20.bin',dtype='d',count=1)[0]
        for amp in [12,10]:
            p=d/f't{r}_{amp}_250_31_3.bin';b=d/f't{r}_{amp}_250_0_0.bin'
            if not p.exists():continue
            a=read(p,r,m);ref=read(b,r,m)
            t=np.arange(421)
            tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(sm(a[0]))**2))]
            at=lambda y:CubicSpline(t,y)(tau)
            y=a[2]-at(ref[2]);k=kpath(p,r,m,a[0]);k0=kpath(b,r,m,ref[0])
            v=sm(a[0],1);v0=sm(ref[0],1)
            for order in (4,2):
                u=model(a,m,0,order);w=model(ref,m,0,order)
                def slip(u,k,v):return (np.sqrt(u*u+k*k)-v*k)/np.sqrt(1-v*v)-u
                delta=slip(u,k,v)-at(slip(w,k0,v0))
                def residual(h):return fit(y-cumulative_trapezoid(h,tau,initial=0))/fit(ref[2])
                print('order',order,'mean k,v',k[210:].mean(),v[210:].mean(),'before and after',residual(u-at(w)),residual(u-at(w)+delta))
