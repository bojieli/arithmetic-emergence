from launch import *
from scipy.ndimage import gaussian_filter1d
import incident
receiver('a')
D=220
Q=charge('b')
def run(mirror,mass,cut,rev):
    name='mirror' if mirror else 'single'
    y=np.load(name+'_incident.npz')['Y']
    if rev:y=y[:,:,:,[0,4,3,2,1]]
    scale=1-Q*(2 if mirror else 1)/D
    r=2*np.arange(582);t=np.arange(22001)*.05
    g=r*scale
    U=single.X(g.clip(max=single.X.x[-1]))*scale
    V=single.P(g.clip(max=single.X.x[-1]))*scale**2
    m=g>single.X.x[-1]
    U[m]=-single.B/r[m,None,None];V[m]=0
    init=(np.array([U,V])*r[None,:,None,None]).tobytes()
    incident.B=single.B;incident.A=Q
    inc=incident.inc(D,r,t,0)[0] if mirror else single.scalar(t,r,D,Q)[0]
    inc=inc.tobytes()
    y=y*np.exp(-(np.maximum(r[:60]-cut,0)/12)**2)[None,:,None,None]
    def phase(z):
        buf=init+z.tobytes()+inc
        ans=subprocess.check_output(['./scatter',str(scale),str(mass)],input=buf)
        p=np.frombuffer(ans).reshape(1101,5)@np.exp(4j*np.pi*np.arange(5)/5)
        return np.unwrap(np.angle(p))
    ref=phase(0*y)
    ls=[]
    for j in range(5):
        p=phase(np.roll(y,j,axis=3))
        ls.append(1e6*(p-ref)[tw]@d/.394591845)
    print('mirror mass cut rev',mirror,mass,cut,rev,'mean SD list',np.mean(ls),np.std(ls),ls,flush=True)
if __name__=='__main__':
    for a in [(True,0,80,True),(False,0,80,True),(True,charge('a'),80,True),(False,charge('a'),80,True),(False,0,80,False),(False,0,40,True)]:
        run(*a)
