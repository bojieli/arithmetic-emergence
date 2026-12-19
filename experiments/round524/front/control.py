from summary import *
def physical(r):
    # Direct 5x960 array with exact counter Fourier sector, y-resolved, w summed.
    h=.5;N=960
    o,wgt,v=band(np.array([0.]),h,r,'y')
    dist=np.array([80,160,240])
    M=np.exp(2j*np.pi*ix*r/5)
    def acc(x):
        m=(4*x-np.roll(x,1,1)-np.roll(x,-1,1))/8
        for i,p in zip(j,b):
            m-=p*(np.roll(x,-i,0)*M**i+np.roll(x,i,0)*M**(-i))
        return -m+(16*(np.roll(x,5,0)+np.roll(x,-5,0))-np.roll(x,10,0)-np.roll(x,-10,0)-30*x)/(300*h*h)
    t,xx,y=read(h,r,'y')
    for dt in [.1,.05]:
        x=np.zeros((N,5),dtype=complex)
        p=np.zeros_like(x);p[0]=v/h
        z=-dt*p;err=0;s=round(dt/.05)
        for l in range(round(180/dt)+1):
            err=max(err,max(abs(x[dist]@v-y[l*s,:3])))
            z,x=x,2*x-z+dt**2*acc(x)
        print('physical',r,dt,err,flush=True)
def velocities():
    for h in [.5,.25,.125,.0625]:
        for d in directions:
            for r in range(3):
                ds=h/np.hypot(*directions[d])
                q=np.linspace(0,np.pi,40001)
                om,wgt,v=band(q,h,r,d)
                vg=np.gradient(om,q,axis=0)*ds
                k=.05
                vals=band(np.array([0.,k*ds]),h,r,d)[0][:,0]
                print('vg',h,d,r,'active max',abs(vg[wgt>1e-7]).max(),'low c',np.sqrt(np.diff(vals**2)[0])/k)
if __name__=='__main__':
    for r in range(3):physical(r)
    velocities()
