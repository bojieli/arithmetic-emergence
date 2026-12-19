from compare import *
from scipy.optimize import minimize_scalar
def full(w,x,u,rho=0.):
    t=w.times
    U,V=w.W(t,x)
    du,dv=np.diff(U),np.diff(V)
    lam=np.sqrt(dv/du)
    L=np.sqrt(du*dv)
    # Bound Taylor uncertainty for every contiguous segment, including both endpoints.
    e=w.e
    p=np.exp(-e*w.F(t+x));q=np.exp(e*w.F(t-x))
    M=np.exp(e)*e*1.875*2/w.d
    def error(a,b,p,q):
        return 1e6*(rho*np.abs(a*p-b*q)/2+rho**2*M*(abs(a)+abs(b))/4)
    left=error(lam,1/lam,p[:-1],q[:-1])
    right=error(lam,1/lam,p[1:],q[1:])
    mid=error(-np.diff(lam),-np.diff(1/lam),p[1:-1],q[1:-1])
    cum=np.r_[0.,0.,mid.cumsum()]
    left[0]=0.
    s=np.r_[0.,np.cumsum(L-1)]*1e6
    def excess(k,ret=False):
        f=u[:,0]+k*u[:,1]-s-cum
        b=f[1:]-right
        z=f[:-1]+left+np.r_[0.,mid]
        d=b-np.minimum.accumulate(z)
        # Minimizing uniform error, origin exact; the other two endpoints can each move by δ.
        pair=d/2
        value=max(0.,pair.max(),b.max())
        if ret:
            j=pair.argmax()+1;i=z[:j].argmin()
            if value==b.max():i=0;j=b.argmax()+1
            return np.array([value,i,j,max(b.max(),d.max())])
        return value
    opt=minimize_scalar(excess,bounds=(-1,1),method='bounded',options={'xatol':1e-11})
    return np.r_[excess(.046,True),opt.x,excess(opt.x,True)]
def run():
    np.set_printoptions(suppress=True,linewidth=220)
    print('position radius, sup readout lower bound, start, end, max violation; coefficient minimizing the bound and its results')
    for label,w,x,u in cases():
        if 'original' in label:continue
        for r in [0.,.0001,.001,.0025,.005,.01,.06]:
            print(label,r,full(w,x,u,r).round(6))
if __name__=='__main__':run()
