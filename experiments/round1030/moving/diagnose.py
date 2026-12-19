from apply import *
from fitrate import local,regressors,integ,train,target
from run import features
from scipy.interpolate import make_interp_spline
def alt(a,z):
    cal,table=ref(a)
    Z=phase(z)
    Y=CubicSpline(cal,table,axis=0,extrapolate=False)(Z)
    x=np.column_stack([features(z)[:,1:],z.mean(1)])-Y[:,1:]
    return Y[:,0],np.c_[x[:,-1]/(1+Y[:,-1]),x[:,:5]]
def slope(h):return np.polyfit(np.arange(480,681),1e6*h[480:681],1)[0]
def check(n,q):
    uni=n==945
    a,_=get((863 if q=='p' else 860) if uni else n,q,'isolated' if uni else 'rest',1)
    b=beta['lmp'.index(q)]
    def detail(z,method='normal'):
        y,x=alt(a,z) if method=='cubic' else local(z,ref(a))
        f=regressors(y,x,3)
        h=integ(f,y,initial=0,axis=0)
        s=(slope(h)*b).reshape(9,6)
        return np.r_[slope(y-np.arange(len(y))),s.sum(),s.sum(0),s[0].sum(),s[1:].sum()]
    seq=[get(n,q,t,1)[0][:681] for t in (['high'] if uni else ['plus','minus'])]
    for meth in ['normal','cubic']:
        x=np.array([detail(z,meth) for z in seq])
        res=x if uni else np.array([.5*(x[0]-x[1]),.5*(x[0]+x[1])])
        print(n,q,meth,res.round(4))
    synthetic=make_interp_spline(np.arange(len(a)),a,k=7,axis=0)(np.arange(681)*np.sqrt(1-.008**2))
    u=detail(synthetic)
    print('playback raw error, correction',n,q,np.round([u[0]+1e6*(1-np.sqrt(1-.008**2)),u[1]],6))
if __name__=='__main__':
    np.set_printoptions(linewidth=140)
    print('rows odd even, columns raw shift, subtracted correction, breakdown by scalar/variation/norm2/norm1/circularity/concentration then by current and lags')
    for n in [969,990,945]:
        for q in ('p' if n==990 else 'lmp'):check(n,q)
