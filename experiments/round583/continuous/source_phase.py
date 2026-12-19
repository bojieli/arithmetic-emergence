import sys,json
sys.path.insert(0,'../../round579/distance')
from estimate import *
from scipy.optimize import minimize_scalar
def rms(x):return np.linalg.norm(x)/np.sqrt(x.size)
folders[280]='../../round579/distance'
class Range:
 def __init__(self,paths=folders):
    self.d=np.array(list(paths))
    self.models=[Project(paths[D]) for D in self.d]
    vec=[]
    for c in self.models:
        T=np.diff(c.X,axis=0).reshape(-1,2,16)
        A=np.zeros((len(T),2,15))
        A[:,0,9:]=T[:,0]@c.P
        A[:,1,:9]=T[:,1]@c.Q
        vec.append(A.reshape(-1,15))
    self.wave=np.array(vec)*1e6
    self.rate=np.stack([c.coef for c in self.models])
    self.Q,R=np.linalg.qr(np.column_stack(vec)*1e6,mode='reduced')
    self.bank=R.reshape(R.shape[0],len(self.models),15).transpose(1,0,2)
 def weights(self,x,mode='primary'):
    a=self.d
    if mode=='linear':
        b=np.zeros(len(a));b[0]=(a[-1]-x)/(a[-1]-a[0]);b[-1]=1-b[0];return b
    v,t=(np.log(a),np.log(x)) if mode=='primary' else (a,x)
    y=np.array([np.prod((t-np.delete(v,i))/(z-np.delete(v,i))) for i,z in enumerate(v)])
    return y*(a/x)**3 if mode=='primary' else y
 def mat(self,x,mode='primary'):
    return np.einsum('i,ijk->jk',self.weights(x,mode),self.bank)
 def feat(self,p):
    u,v=complex(*p[:2]),complex(*p[2:])
    return np.r_[even(u,v),odd(u,v)]
 def fit(self,y,mode='primary',lo=250,hi=305):
    datum=1e6*np.diff(y,axis=0).ravel()
    z=self.Q.T@datum
    def relax(x):
        A=self.mat(x,mode)
        return np.linalg.norm((z-A[:,0])-A[:,1:]@np.linalg.lstsq(A[:,1:],z-A[:,0],rcond=None)[0])
    init=minimize_scalar(relax,method='bounded',bounds=(lo,hi)).x
    def loss(p):
        return self.mat(p[0],mode)@self.feat(p[1:])-z
    o=least_squares(loss,np.r_[init,np.zeros(4)],bounds=(np.r_[lo,[-np.inf]*4],np.r_[hi,[np.inf]*4]))
    D=o.x[0];a=o.x[1:]
    u,v=complex(*a[:2]),complex(*a[2:])
    w=self.weights(D,mode)
    c=w@self.rate
    pred=c@self.feat(a)[:5]
    fitted=self.Q@(loss(o.x)+z)
    sigma=rms(fitted-datum)
    # First-order sensitivity and quadrature phase loss
    J=self.Q@o.jac
    delay=np.gradient(fitted.reshape(-1,4),axis=0).ravel()
    def gap(N):
        q=J[:,0];return rms(q-N@np.linalg.lstsq(N,q,rcond=None)[0])
    L,R=u-v,u+v
    phase=np.stack([(-L.imag*(J[:,1]-J[:,3])+L.real*(J[:,2]-J[:,4]))/2,(-R.imag*(J[:,1]+J[:,3])+R.real*(J[:,2]+J[:,4]))/2],axis=1)
    gains=rms(J[:,0]),gap(phase),gap(J[:,1:]),gap(np.column_stack([J[:,1:],delay]))
    def rival(x):
        A=self.mat(x,mode)
        h=loss(o.x)+z-A[:,0]
        return np.linalg.norm(h-A[:,1:]@np.linalg.lstsq(A[:,1:],h,rcond=None)[0])/np.sqrt(datum.size)
    def scan(a,b):
        if a>b:return np.inf
        g=np.linspace(a,b,int((b-a)*4)+2)
        vals=np.array([rival(k) for k in g])
        minima=np.where((vals[1:-1]<vals[:-2])&(vals[1:-1]<vals[2:]))[0]+1
        return min([np.min(vals)]+[minimize_scalar(rival,bounds=(g[k-1],g[k+1]),method='bounded').fun for k in minima])
    cert=min(scan(lo,D-1),scan(D+1,hi))/2
    return D,u-v,u+v,pred-c[0],pred,init,sigma,*gains,cert
if __name__=='__main__':
 c=Range()
 for n,D in [('563',260),('566',260),('572',290),('566far',300)]:
    folder=Path(f'../../round{n[:3]}/compact')
    if n.endswith('far'):folder=folder/'far'
    x=np.load(folder/'blind.npz')['raw']
    cases=json.load(open(folder/'sealed.json'))['cases']
    for i,p in enumerate(cases):
        L,R=[complex(*p[k]) for k in ('left','right')]
        for mode in ['primary','quadratic','linear']:
            d,l,r,*v=c.fit(x[...,i],mode)
            print(n,i,mode,D,d,max(abs(l-L),abs(r-R)),*v)
