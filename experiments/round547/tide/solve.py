from launch import *
a0=float(sys.argv[1])
import incident,moving
from scipy.interpolate import CubicSpline
receiver('a')
D=260;h=2;M=5;dt=.05;Q=charge('b')
incident.A=moving.A=Q
incident.B=moving.B=single.B
r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
scale=1-2*Q/D
g=r*scale
U=single.X(g.clip(max=single.X.x[-1]))*scale
V=single.P(g.clip(max=single.X.x[-1]))*scale**2
m=g>single.X.x[-1]
U[m]=-single.B/r[m,None,None];V[m]=0
x,wg=np.polynomial.legendre.leggauss(4*(M-1)+1)
ell=np.arange(M)*2
mat=eval_legendre(ell[None,:],x[:,None])[len(x)//2:]
wg=wg[len(x)//2:].copy();wg[0]/=2
mat2=mat*wg[:,None]*(2*ell[None,:]+1)
init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
wave=np.empty((len(t),len(r),M))
wave[:,:,0]=incident.inc(D,r,t,0)[0]
for i in range(1,M):wave[:,:,i]=moving.run_moving(r,t,D,2*i,2)
def solve(extra):
    raw=bytearray(init)
    raw.extend(extra[0].tobytes())
    raw.extend(extra[0].tobytes())
    raw.extend(extra[1].tobytes())
    for n in range(1101):
        if n+2<=1100:raw.extend(extra[n+2].tobytes())
        raw.extend(wave[n*20:n*20+20].tobytes())
    y=np.frombuffer(subprocess.check_output(['./wide','2','.05',str(scale),'5'],input=bytes(raw))).reshape(1101,-1)
    data=y[:,13:].reshape(1101,16,5)
    ref=np.exp(4j*np.pi*np.arange(5)/5)
    z=data[:,0]@ref+extra[:,0,0,0,0]@ref
    s=data[:,1:].reshape(1101,3,5,5)@ref/r[10:31:10][None,:,None]
    s+=extra[:,10:31:10,:,0,0]@ref
    a=y[:,:13]+(extra[:,:,:,0].mean(axis=(-1,-2))[:,38:51,0]*r[None,38:51])
    rr=np.array([80,88,96])
    def diff(l):return (a[tw[:,None]-rr+l,(rr+l-76)//2]-a[tw[:,None]-rr-l,(rr-l-76)//2])/(2*l)
    return np.unwrap(np.angle(z)),s,1e6*w@((4*diff(2)-diff(4))/3)
if __name__=='__main__':
    extra=np.load(f'wave_{a0}.npy')[:,:,:,:,:, [0,4,3,2,1]].copy()
    extra[:,:,:,0]-=wave[::20,:100,:,None,None]
    extra[:,:,0,0]+=2*Q/D
    p0,s0,sh0=solve(np.zeros_like(extra))
    for cut in ([102,140] if a0 else [140]):
        weight=np.exp(-(np.maximum(0,r[:100]-cut)/10)**2)
        buf=extra*weight[None,:,None,None,None,None].astype('f')
        if cut==102:buf[:,60:]=0.0
        scores=[]
        for j in range(5):
            z,s,sh=solve(np.roll(buf,j,axis=5))
            phase=1e6*(z-p0)[tw]@d/.394591845
            base=np.load("baseline.npz");net=base["baseline"]+phase*.394591845/base["rate"]-(sh-sh0)
            print('cut j phase shell net',cut,j,phase,sh-sh0,net,flush=True)
            scores.append(net)
            np.savez_compressed(f'amp_{a0}_{cut}_{j}.npz',z=z,s=s,sh=sh,net=net)
        print('cut mean sd',cut,np.mean(scores,axis=0),np.std(scores,axis=0),flush=True)
