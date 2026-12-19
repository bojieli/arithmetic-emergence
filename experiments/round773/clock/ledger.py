from pathlib import Path
import numpy as np,csv
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from functools import lru_cache
root=Path('../..')
c=.712768189823743
Q={'M':1.4458425181119008,'W':.8879636367810232}
@lru_cache(None)
def load(path):
    a=np.loadtxt(path)
    assert np.isfinite(a).all()
    return a
def track(path,r):
    a=load(path);y=a[a[:,2]==r]
    return y.reshape(int(max(y[:,0])+1),-1,y.shape[-1])
def records(T,law,h,D,r,kind='MW'):
    src='round764/composition' if T==440 else 'round767/late'
    if kind=='WW':
        a=track(root/f'round759/zero/tour_pair{D}_{h}_440_2.txt',r)
        b=np.repeat(track(root/f'round759/zero/tour_iso_{h}_440_2.txt',r),2,axis=1)
        y=load(root/f'round762/emission/tour_pair{D}_{h}_440_2.txt')
        H=-np.stack([y[:,2],y[:,2]],axis=1)
        grad=H/D+np.gradient(H,axis=0)/c
    else:
        a,m,w=[track(root/src/f'{law}_{tag}{D}_{h}_{T}_2.txt',r) for tag in ['mw','m','w']]
        b=np.stack([m[:,0],w[:,1]],axis=1)
        probe=np.stack([w[:,0],m[:,1]],axis=1)
        H=-probe[:,:,7];grad=probe[:,:,9]*[-1,1]
    return a,b,H,grad
def run(T,law,h,D,r,kind,span):
    a,b,H,grad=records(T,law,h,D,r,kind)
    t=np.arange(T+1)
    G=b[:,:,7]-a[:,:,7]
    raw=(a[:,:,3]-b[:,:,3])*[1,-1]
    x=savgol_filter(raw,span,3,axis=0);v=savgol_filter(raw,span,3,axis=0,deriv=1)
    x[:span//2]=0;v[:span//2]=0
    ret=lambda y:np.stack([np.interp(t-D/c,t,u,left=0.)for u in y.T[::-1]],axis=1)
    sr=ret(x);vr=ret(v)
    g=H/D+np.gradient(H,axis=0)/c
    rec=grad*x
    src=g*sr+H*vr/c
    kin=.5*(v/c)**2
    def integ(y):return cumulative_trapezoid(y,axis=0,initial=0)
    def tau(h):return t[:,None]-integ(h)
    def age(h):return np.stack([CubicSpline(t,b[:,i,6])(s) for i,s in enumerate(tau(h).T)],axis=1)
    def windows():
        if T==440:
            center=round(D/c)
            return [(center-40,center+40),(340,390),(390,440),(380,440),(410,440)]
        return [(390,440),(440,500),(480,720),(540,720),(500,600),(600,720),(660,720)]
    components={'probe':H,'central':G,'fractional':G/(1+b[:,:,7]),'move':rec,'source':src,'kinetic':kin,'grad_bias':(grad-g)*x}
    for lo,hi in windows():
        sl=slice(lo,hi+1);z=t[sl]-.5*(lo+hi)
        slope=lambda y:(z@y[sl])/(z@z)
        omega=slope(b[:,:,6])
        shift=lambda y:(slope(y)/omega-1)*1e6
        def harmonic():
            out=[]
            for i in range(2):
                A=np.column_stack([np.ones(len(z)),z,*[f(2*omega[i]*z)*z**k for k in range(3) for f in [np.sin,np.cos]]])
                rate=lambda q:np.linalg.lstsq(A,q[sl,i,6],rcond=None)[0][1]
                out.append((rate(a)/rate(b)-1)*1e6)
            return np.array(out)
        obs=shift(a[:,:,6])
        rates={k:-1e6*slope(integ(y))for k,y in components.items()}
        fits=dict(obs=obs,harmonic=harmonic(),mean=-1e6*H[sl].mean(axis=0),**rates)
        fitage={}
        for name,f in [('age',H),('age_move',H+rec),('age_kinetic',H+rec+kin),('age_all',H+rec+kin+src)]:
            if name not in cache:cache[name]=age(f)
            fitage[name]=shift(cache[name])
        fits.update(fitage)
        for i in range(2):
            fit={key:y[i] for key,y in fits.items()}
            names=kind[i]+kind[1-i]
            out.append(dict(T=T,law=law,h=h,D=D,r=r,kind=kind,receiver_source=names,side=i,span=span,lo=lo,hi=hi,omega=omega[i],nom=-1e6*c*Q[kind[1-i]]/D,**fit))
if __name__=='__main__':
 out=[]
 for T in [440,720]:
    for law,h in [('tour','.04'),('tour','.08'),('uniform','.04')]:
        if T==720 and law=='uniform':continue
        for kind in (['MW','WW'] if law=='tour' and T==440 else ['MW']):
            for D in [200,240]:
                for r in (28,36,42):
                    for span in (25,41,61):
                        cache={}
                        run(T,law,h,D,r,kind,span)
 with open('ledger.csv','w') as f:
    writer=csv.DictWriter(f,fieldnames=out[0].keys());writer.writeheader();writer.writerows(out)
