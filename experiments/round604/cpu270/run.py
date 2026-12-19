from launch import *
a0=float(sys.argv[1])
import incident,moving
from scipy.interpolate import CubicSpline
receiver('a')
D=270;h=2;M=9;dt=.05;Q=charge('b')
incident.A=moving.A=Q
incident.B=moving.B=single.B
r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
scale=1-2*Q/D
g=r*scale
U=single.X(g.clip(max=single.X.x[-1]))*scale
V=single.P(g.clip(max=single.X.x[-1]))*scale**2
m=g>single.X.x[-1]
U[m]=-single.B/r[m,None,None];V[m]=0
x,wg=np.polynomial.legendre.leggauss(2*M-1)
ell=np.arange(M)
mat=eval_legendre(ell[None,:],x[:,None])
wg=wg*.5
mat2=mat*wg[:,None]*(2*ell[None,:]+1)
init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
wave=np.empty((len(t),len(r),M))
wave[:,:,0]=incident.inc(D,r,t,0)[0]
for i in range(1,M):wave[:,:,i]=moving.run_moving(r,t,D,i,2) if i%2==0 else 0
def solve(extra):
    raw=bytearray(init)
    raw.extend(extra[0].tobytes())
    raw.extend(extra[0].tobytes())
    raw.extend(extra[1].tobytes())
    for n in range(1101):
        if n+2<=1100:raw.extend(extra[n+2].tobytes())
        raw.extend(wave[n*20:n*20+20].tobytes())
    y=np.frombuffer(subprocess.check_output(['./wide','2','.05',str(scale),'9'],input=bytes(raw))).reshape(1101,-1)
    data=np.concatenate([y[:,13:18],y[:,18+2125:]],axis=1).reshape(1101,28,5)
    lines=y[:,18:18+2125].reshape(1101,85,5,5)
    ix=np.arange(-42,43)
    ext=extra[:,:,:,0][:,abs(ix)]*np.where(ix[:,None]<0,(-1)**ell,1)[None,:,:,None,None]
    lines=lines+ext.sum(axis=2)
    ref=np.exp(4j*np.pi*np.arange(5)/5)
    z=data[:,0]@ref+extra[:,0,0,0,0]@ref
    s=data[:,1:].reshape(1101,3,9,5)@ref/r[10:31:10][None,:,None]
    s+=extra[:,10:31:10,:,0,0]@ref
    co=data[:,1:].reshape(1101,3,9,5)[:,1,:,0]/40
    co+=extra[:,20,:,0,0,0]+wave[::20,20]
    co[:,0]+=scale-1
    center=data[:,0,0]+extra[:,0,0,0,0,0]+wave[::20,0,0]+scale-1
    raw=np.column_stack([co@((-1.)**ell),center,co.sum(axis=1),co@eval_legendre(ell,0)])
    np.save("raw"+str(int(a0))+".npy",raw)
    a=y[:,:13]+(extra[:,:,:,0].mean(axis=(-1,-2))[:,38:51,0]*r[None,38:51])
    rr=np.array([80,88,96])
    def diff(l):return (a[tw[:,None]-rr+l,(rr+l-76)//2]-a[tw[:,None]-rr-l,(rr-l-76)//2])/(2*l)
    return np.unwrap(np.angle(z)),s,lines@ref,1e6*w@((4*diff(2)-diff(4))/3)
