from launch import *
from scipy.ndimage import map_coordinates
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
def decompose(D=220):
    receiver('a')
    h=2
    a=extended.sim(D,charge('b'),9,h,.05)
    np.savez_compressed('ax.npz',W=a[:,:,:,:5]+1j*a[:,:,:,5:10])
def analyze(D=220):
    a=np.load('ax.npz')['W']
    y=np.load('emit.npy',mmap_mode='r')
    q=np.exp(4j*np.pi*np.arange(5)/5)
    x=np.arange(-100,101,2)
    ref=a[:,abs(x)//2,:,:]
    A=(ref*np.where(x>=0,1,-1)[None,:,None,None]**np.arange(9)[None,None,:,None]).sum(axis=2)
    B=y[:,(D-x-60)//2].sum(axis=2)@q
    time=np.arange(1101)
    def sensor(W):
        p=(abs(W)**2).sum(axis=2)
        def integral(y):return CubicSpline(x,cumulative_trapezoid(y,x,axis=1,initial=0),axis=1)
        def sample(f,u):
            k=np.clip(np.searchsorted(x,u)-1,0,len(x)-2)
            d=u-x[k]
            c=f.c[:,k,time]
            return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
        a=integral(p);b=integral(p*x)
        pos=np.zeros(1101)
        def diff(f):return sample(f,pos+40)-sample(f,pos-40)
        for _ in range(6):pos=diff(b)/diff(a)
        v=savgol_filter(pos,41,3,deriv=1)
        pos=savgol_filter(pos,41,3)
        val=sample(CubicSpline(x,W[:,:,0],axis=1),pos)
        return v[tw],np.unwrap(np.angle(val))[tw],pos[tw]
    v0,p0,z0=sensor(A)
    for rev in (True,False):
        rec=[]
        for j in range(5):
            v,p,z=sensor(A+q[j]*(B.conj() if rev else B))
            raw=(p-p0)@d/.394591845
            kin=w@((np.sqrt(1-v*v)-np.sqrt(1-v0*v0))*.995)
            inc=w@(-charge('b')*(z-z0)/(D-z0)**2)
            rec.append(np.array([raw,kin,inc,raw-kin-inc])*1e6)
        print('rev',rev,'phase kin incoming net',np.array(rec),'mean',np.mean(rec,axis=0),'sd',np.std(rec,axis=0))
if __name__=='__main__':
    decompose()
    analyze()
