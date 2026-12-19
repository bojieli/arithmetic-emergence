import numpy as np
from scipy.integrate import cumulative_trapezoid as cum,solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
def load(w):
    f=np.load('../../round466/native/native_'+w+'_4.npz')
    x=f['X']; r=f['r']
    neutral=-r*(x-1).mean((1,2))
    A=np.mean(neutral[480:721])
    W=x@np.exp(4j*np.pi*np.arange(5)/5)
    I=(abs(W)**2).sum(axis=1)
    # dQ(r)/dr from Δmean X, i.e. −r neutral''
    density=-r*CubicSpline(r,neutral)(r,2)
    return A,r,I,density
prof=dict(a=load('0.394591845'),b=load('0.407'))
def moment(r,f,R):
    g=r<=R
    return np.sum((r*r*f)[g])/np.sum(f[g])
for tag,(A,r,I,q) in prof.items():
    print('profile',tag,A,'R, mean r² (3D counter, axial counter, scalar), scalar charge')
    for R in [40,60,80,100,140,180]:
        print(R,*[round(moment(r,f,R),5) for f in [I*r*r,I,q]],q[r<=R].sum()*.25)
def pair(tags,D0,T,silent=False):
    A,B=[prof[z][0] for z in tags]
    def rhs(t,y):
        x,z,v,w=y
        return v,w,B/(z-x)**2,-A/(z-x)**2
    sol=solve_ivp(rhs,(0,T),[-D0/2,D0/2,0,0],rtol=1e-12,atol=1e-13,dense_output=True)
    assert sol.success
    def path(t):
        shape=np.shape(t)
        return sol.sol(np.maximum(np.ravel(t),0)).reshape((4,)+shape)
    def field(t,x,b):
        R=np.hypot(path(t)[1]-x,b)
        for _ in range(12):
            z=path(t-R)
            R=np.hypot(z[1]-x,b)
        return -B*np.sqrt(1-z[3]**2)/(R+z[3]*(z[1]-x))
    t=np.arange(T+1,dtype=float)
    x,z,v,w=path(t);D=z-x
    tmp=field(t,x,0)
    den=np.sqrt(1-v*v)
    kin=(1-B/D)*(den-1)
    corr=(tmp+B/D)*den
    pred=B/(2*D)*(w*w+A/D)
    # jerk of inward source acceleration A/D² along the Newtonian path
    jerk=2*A*(v-w)/D**3
    # t before past reaches release: exact −B/(z0−x)
    short=np.where(t<=D0/2-x,(B/D-B/(D0/2-x))*den,pred)
    third=np.where(t<=D0/2-x,short,(pred-B*D*jerk/3)*den)
    f=np.stack([kin,corr,pred,short,third],axis=0)
    if silent:return path,field
    windows={120:[(140,320)],180:[(150,300),(300,450),(450,600)],220:[(150,300),(450,600),(700,900),(900,1100)],260:[(700,900),(900,1100)]}
    for a,b in windows[D0]:
        g=(t>=a)&(t<=b);dt=t[g]-np.mean(t[g])
        rates=cum(f,t,axis=1,initial=0)[:,g]@dt/(dt@dt)
        print(tags,D0,a,b,'Dend %.3f'%D[b],*['%.4f'%(r*1e6) for r in rates])
    return path,field
if __name__=='__main__':
    print('tags D0 start end Dend kinetic, retarded corr, low-v expansion, release-fixed expansion, cubic in ppm')
    for d,T in [(120,320),(180,600),(220,1100),(260,1100)]:
        for p in ['aa','bb','ab','ba']:
            pair(p,d,T)
