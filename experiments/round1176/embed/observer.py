import numpy as np,sys
sys.path.insert(0,'../../round600/abelian')
from bands import make,kernels
M,C=make(1);ev,K=kernels(M)
_,L=kernels(C)
E=np.eye(5)[np.arange(125)//25]
I=np.eye(5)
D=lambda k:2*I-np.roll(I,k,axis=1)-np.roll(I,-k,axis=1)
d=D(1)/8
assert (8*M@E==E@(8*d)).all()
print('x projection native C',np.max(abs(M@E-E@d)),np.max(abs(C@E-E@d)))
for k in (1,2):
 H=I[(np.arange(125)//25+k*(np.arange(125)//5%5))%5]
 assert np.all(8*M@H==H@(D(1)+D(k)))
M625,_=make(5)
assert np.allclose(M625@np.repeat(E,5,axis=0),np.repeat(E@d,5,axis=0))
print('projection of first two bands at source (x fibers)',np.round(K[1:3]@E/25,8))
print('Abelian sorted mismatch',max(abs(np.sort(K[1])-np.sort(L[1])))/10)
# Known-spectrum displacement signal.
t=np.arange(81)*2
omega=np.sqrt(ev[1:])
F=np.array([np.ones(81),t,*[np.sin(w*t)/w for w in omega]]).T
W=np.linalg.pinv(F)
def estimate(y):
 b=W@y
 return b[2]/b[1]/10
def error(v):return max(abs(np.sort(v)-np.sort(K[1]/10)))
g=np.random.default_rng(1176)
y=F[:,1:]@K/125
obs=g.uniform(-1,1,125)+g.uniform(.5,2,125)*(y+g.uniform(-1e-7,1e-7,y.shape))
print('linear exact, gain offset noise sort errors',error(estimate(y)),error(estimate(obs[:,g.permutation(125)])))
# Projecting all sources and observations onto fiber averages.
yp=F[:,1:]@L/125
print('projected impulse comparison',np.max(abs((y-yp)@E/25)),'max projected B1',np.max(abs(estimate(y@E/25))))
def response(step,paired=False):
    # Group coefficient fields in columns for amplitudes including zero
    amps=np.r_[0,.009208151015845567/4.**np.arange(7)]
    if paired:amps=np.r_[amps[1:],-amps[1:]]
    phase=np.arange(5)[:,None]*2*np.pi/5
    a=np.cos(phase)*amps
    b=np.sqrt(ev[2])*np.sin(phase)*amps
    r=np.zeros((125,len(amps)));q=r.copy();q[0]=1
    signals=[]
    J=np.stack([np.where(row<0)[0]for row in M]).T
    idx=np.arange(125)//25
    def rhs(a,b,r,q):
        X=1+a;V=X[idx]
        f=d@(a*(2+a))
        y=V*r
        A=(4*y-y[J[0]]-y[J[1]]-y[J[2]]-y[J[3]])/8
        return b,-.5*X*f,q,-.5*f[idx]*r-V*A
    def inc(x,k,dt):return tuple(a+dt*p for a,p in zip(x,k))
    X=(a,b,r,q)
    for i in range(round(160/step)+1):
        if i%round(2/step)==0:signals.append(X[2].copy())
        a=rhs(*X);b=rhs(*inc(X,a,step/2));c=rhs(*inc(X,b,step/2));d1=rhs(*inc(X,c,step))
        X=tuple(x+step/6*(i+2*j+2*k+l)for x,i,j,k,l in zip(X,a,b,c,d1))
    y=np.array(signals)
    if paired:return y
    for j,a in enumerate(amps):
        print('dt A B1err',step,a,error(estimate(y[:,:,j])))
if __name__=='__main__':
 for h in [.02,.01]:response(h)
