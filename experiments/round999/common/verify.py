import sys
sys.path.append('../../round994/flat')
from evaluate import *
from functools import lru_cache
@lru_cache(None)
def states(q,dt):
    return dict(np.load(f'states_1_{V.tags[q]}_1.0_{dt}.npz'))
def shifts(q,h,dt):
    r=states(q,dt)
    a=r['0.0'];c=coord(states('l',dt)['0.0'])
    par=np.load('parameters.npz')[q]
    baseline=readings(q,c,a,a,par)[0]
    def age(s):
        u=readings(q,c,a,r[str(s)],par)[0]
        return np.stack([(CubicSpline(v,T)(x[2096:2177])-T[2096:2177]).mean()for x,v in zip(u.T,baseline.T)])*1.e6
    p,m=age(h),age(-h)
    return np.stack([p,m,(p-m)*.5,(p+m)*.5])
def test(dt,h):
    f=np.load('drive.npz')
    i,j=f['pair']
    Y=np.stack([shifts(q,h,dt) for q in 'lmp'])
    pred=f['pred']*h
    err=Y[:,2]-pred[:,None]
    g=Y[i]-Y[j]
    gap=pred[i]-pred[j]
    print('dt',dt,'amplitude',h,'columns',methods)
    print('shifts +,-,odd,even',Y.round(4))
    print('minimum absolute',abs(Y[:,:2]).min(),'odd predicted gap',gap,'odd error',err.round(4))
    print('gaps +,-,odd,even',g.round(4),'worst fractional discrepancy',max(abs(g[2]/gap-1)))
    return Y
if __name__=='__main__':
    y=test(.0625,1.)
    if len(sys.argv)>1:
        x=test(.04,1.);z=test(.04,.5)
        print('step sensitivity odd',(x[:,2]-y[:,2]).round(4))
        print('odd full minus twice half',(x[:,2]-2*z[:,2]).round(4))
        print('even full minus four half',(x[:,3]-4*z[:,3]).round(4))
