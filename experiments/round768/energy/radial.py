from check import *
from scipy.fft import dst
import io, subprocess
def free(U,n):
    L=4*np.eye(125)-np.eye(125)[idx[:,1:]].sum(1)
    mu,Z=np.linalg.eigh(L/8)
    r=np.arange(1,n)*.04
    u,v=values(U,np.minimum(96.,c*r))
    k=np.arange(1,len(r)+1)*np.pi/(.04*(len(r)+1))
    x,y=[dst((Z[:,1:].T@a)*r,type=1,norm='ortho') for a in [u,v]]
    om2=mu[1:,None]+k*k
    beta=k/np.sqrt(om2)
    e=.5*(y*y+om2*x*x)*.04/125
    print('free E, ballistic ratio',(e.sum()),(e*(1-beta**2)*np.arctanh(beta)/beta).sum()/e.sum(),flush=True)
def run(U,scale,dr,dt):
    n=int(525/dr)+4
    a=values(U,np.minimum(96.,np.arange(n)*dr*c))*scale
    cmd=['./radial',str(n),str(dr),str(dt)]
    y=subprocess.check_output(cmd,input=idx.astype('i').tobytes()+a.tobytes())
    t,q,S,A,E=np.loadtxt(io.BytesIO(y)).T
    j=np.flatnonzero((t>=80)&(t<=100))
    def mean(x):return (.5*(x[j[0]]+x[j[-1]])+x[j[1:-1]].sum())/(len(j)-1)
    e=mean(E)
    gap=(A[j[-1]]-A[j[0]])/20
    qbar=np.interp(170+np.arange(80,101),t,q).mean()
    R=(np.diff(q)**2).sum()/dt
    print('at age150',np.interp(320,t,q)/e);print('radial f dr dt, E, S/E-1, dA/E, identity residual, Q, R/E, (E-Q-R)/E',scale,dr,dt,e,mean(S)/e-1,gap/e,(mean(S)-e-gap)/e,qbar,R/e,1-(qbar+R)/e,flush=True)
for tag in ('weak','mixed'):
    _,U=init(tag)
    print(tag)
    free(U,4096)
    free(U,8192)
    for dt in (.1,.05,.025):run(U,.001,.5,dt)
    for scale in ([.01,.25,.5,1.,1.25] if tag=='weak' else [1.]):
        run(U,scale,1.,.1)
    run(U,1.,.5,.05)
