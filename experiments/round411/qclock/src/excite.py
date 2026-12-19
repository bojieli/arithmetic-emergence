import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
# excitation relative to the exactly boosted reference, from an end snapshot of ax (core region r<R)
def readsnap(fn):
    with open(fn,'rb') as f:
        k0,k1,j1,NF=np.fromfile(f,dtype=np.int32,count=4);h,z0,t,zc=np.fromfile(f,dtype=np.float64,count=4)
        a=np.fromfile(f,dtype=np.float64).reshape(NF,k1-k0+1,j1+1)
    z=z0+h*np.arange(k0,k1+1);rho=(np.arange(j1+1)+.5)*h
    return a,z,rho,t,zc,h
def run(fn,b,v,R=40.):
    a,z,rho,t,zc,h=readsnap(fn)
    d=np.load('sol%s.npz'%b);r=d['r'];u=d['u'];Y=d['Y'];w=float(d['w'])
    g=1/np.sqrt(1-v*v)
    Z,P=np.meshgrid(z,rho,indexing='ij')
    best=None
    for dz in np.linspace(-1.5,1.5,31):
        zp=g*(Z-zc-dz);rr=np.sqrt(P**2+zp**2);win=np.sqrt(P**2+(Z-zc-dz)**2)<R
        ref=np.array([np.interp(rr,r,u[i])/np.sqrt(2) for i in range(5)])
        sim=a[10:15]+1j*a[15:20]
        num=(np.conj(ref)*sim)[:,win].sum();th=np.angle(num)
        # phase gradient of the boosted state, e^{i w g v z}
        ph=np.exp(1j*(th+w*g*v*(Z-zc-dz)))
        # allow the tilt: fit k as well by scanning is overkill; use boosted wavenumber
        diff=np.sqrt((np.abs(sim-ref*ph)**2)[:,win].sum()/ (np.abs(ref)**2)[:,win].sum())
        if best is None or diff<best[0]:best=(diff,dz,th)
    diff,dz,th=best
    zp=g*(Z-zc-dz);rr=np.sqrt(P**2+zp**2);win=np.sqrt(P**2+(Z-zc-dz)**2)<R
    Yref=np.array([np.interp(rr,r,Y[i]) for i in range(5)])
    dY=np.sqrt(((a[:5]-Yref)**2)[:,win].sum()/((Yref-1)**2)[:,win].sum())
    return diff,dY,dz,th,t
if __name__=='__main__':
    b=sys.argv[1];v=float(sys.argv[2])
    for fn in sys.argv[3:]:
        d,dY,dz,th,t=run(fn,b,v)
        print('%-50s t=%.0f  rel psi deviation %.2e (shift %.2f)  rel Y-1 deviation %.2e'%(fn.split('/')[-1],t,d,dz,dY))
