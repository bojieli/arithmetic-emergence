import sys
sys.path.insert(0,'../../round561/projection')
from once import *
import json
from scipy.optimize import least_squares
base=Once(empirical)
def predict(u,v):
    bias=base.L[0]*u.real+base.byj[0]*u.imag+base.qj[0]*abs(u)**2+base.Dj[0]*abs(v)**2
    return u-v,u+v,bias,base.c[0]+bias
old=Path('../../round563/compact')
cases=json.load(open(old/'sealed.json'))['cases']
L,R=[np.array([complex(*pair[k]) for pair in cases]) for k in ('left','right')]
u=np.r_[0,1,-1,0,1j,(1+1j)/2,(L+R)/2]
v=np.r_[0,0,0,1,0,(1-1j)/2,(R-L)/2]
def odd(a,b):
    return np.stack([b.real,b.imag,(a*b).real,(a*b).imag,(a*b.conjugate()).real,(a*b.conjugate()).imag],axis=-1)
def even(a,b):
    return np.stack([np.ones_like(a.real),a.real,a.imag,abs(a)**2,abs(b)**2,(a*a).real,(a*a).imag,(b*b).real,(b*b).imag],axis=-1)
def train(k):
    return np.concatenate([np.load(old/f)[k] for f in ('cal.npz','blind.npz')],axis=-1)
def extrapolate(x,t,n,order=112,history=350):
    z=x[t-history:t].reshape(history,-1)
    z=z/np.maximum(1e-15,np.std(z,axis=0))
    y=np.lib.stride_tricks.sliding_window_view(z,order+1,axis=0).reshape(-1,order+1)
    a=np.linalg.lstsq(y[:,:-1],y[:,-1],rcond=1e-10)[0]
    out=x.copy()
    for j in range(t,t+n):
        out[j]=np.einsum('i,i...->...',a,out[j-order:j])
    return out
def solve(cal,target,t=0,n=8,r=0,d=1,full=1,fore=False,idx=slice(None)):
    if fore:cal=extrapolate(cal,t,n)
    def vec(z):
        a=z[t:t+n,r] if r is not None else z[t:t+n]
        return np.diff(a,n=d,axis=0).reshape(-1,2,z.shape[-1])
    seq=vec(cal[...,idx])
    b=vec(target)
    p=9 if full else 5
    D=seq[:,0]@np.linalg.pinv(odd(u[idx],v[idx]).T)
    S=seq[:,1]@np.linalg.pinv(even(u[idx],v[idx])[:,:p].T)
    def invert(o,s):
        def resid(x):
            a,b=complex(*x[:2]),complex(*x[2:])
            return 1e7*np.r_[D@odd(a,b)-o,S@even(a,b)[:p]-s]
        fit=least_squares(resid,np.zeros(4))
        x=fit.x
        return (*predict(complex(*x[:2]),complex(*x[2:])),np.linalg.norm(fit.fun),np.linalg.svd(fit.jac,compute_uv=False)[-1])
    return [invert(*obs.T) for obs in b.transpose(2,0,1)]
if __name__=='__main__':
    for k in ['raw','variance','intensity']:
        c=train(k)
        y=np.load('../compact/far/blind.npz')[k]
        for name,kw in [('primary',dict(t=400)),('late',dict(t=650)),('first',dict(t=0)),('three',dict(t=400,n=3)),('two',dict(t=400,n=2,r=None)),('snap',dict(t=400,n=1,r=None,d=0)),('r40',dict(t=400,r=1)),('shortEven',dict(t=400,full=0)),('forecast',dict(t=400,fore=True)),('forecastLate',dict(t=650,fore=True))]:
            for i,p in enumerate(solve(c,y,**kw)):print(k,i,name,*p)
