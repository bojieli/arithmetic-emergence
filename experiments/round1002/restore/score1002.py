import sys
sys.path.append('../../round994/flat')
from evaluate import *
from functools import lru_cache
@lru_cache(None)
def states(q,hold,dt):
    if hold=='previous':
        return dict(np.load(f'../../round999/common/states_1_{V.tags[q]}_1.0_{dt}.npz'))
    return dict(np.load(f'{hold}_{q}_{dt}.npz'))
def shifts(q,hold,dt,standard=None,h=1.):
    r=states(q,hold,dt)
    a=r['0.0']
    c=coord(states('l',standard or hold,dt)['0.0'])
    par=np.load('../../round994/flat/parameters.npz')[q]
    baseline=readings(q,c,a,a,par,True)[0]
    ix=T[2096:2177]
    def age(s):
        z=r[str(s)]
        assert abs(z[0]-a[0]).max()==0
        u,g=readings(q,c,a,z,par,True)
        assert np.diff(u,axis=0).min()>0
        return np.stack([(CubicSpline(v,T)(x[ix])-ix).mean()for x,v in zip(u.T,baseline.T)])*1.e6,g
    (p,g),(m,k)=age(h),age(-h)
    if standard is None:
        phi=phase(a,'project')
        Z=V.mode(a,2)
        trend=np.polyfit(T,phi,1)
        ell=np.polyfit(ix,phi[ix],1)
        proj=abs(Z@Z[0].conj())/(np.linalg.norm(Z,axis=1)*np.linalg.norm(Z[0]))
        print(q,hold,'isolated global and late omega, projection minimum, std matched phase residual, max g',trend[0],ell[0],min(proj),np.std(phi-np.polyval(trend,T)),max(g.max(),k.max()))
    return np.stack([p,m,(p-m)*.5,(p+m)*.5])
def trial(dt):
    print('dt',dt,'columns',methods)
    ans={}
    for hold in ['stripped','loaded']:
        y=np.stack([shifts(q,hold,dt)for q in 'lmp'])
        ans[hold]=y
        print(hold,'odd and even',y[:,2:].round(3))
        print('W-P gap +,-,odd,even',(y[0]-y[2]).round(3))
    x,y=ans.values()
    z=x[0]-x[2];u=y[0]-y[2]
    print('ratios loaded/stripped odd',u[2]/z[2])
    a=np.stack([shifts(q,'previous',dt,'previous') for q in 'lmp'])
    print('max abs stripped shift changes vs prior',abs(x-a).max())
    b=np.stack([shifts(q,'loaded',dt,'stripped') for q in 'lmp'])
    print('max abs loaded shift changes given stripped W coordinate',abs(y-b).max())
    return y
if __name__=='__main__':
    y=trial(.0625)
    if len(sys.argv)>1:
        z=trial(.04)
        print('step sensitivity loaded odd',(z-y)[:,2].round(3))
