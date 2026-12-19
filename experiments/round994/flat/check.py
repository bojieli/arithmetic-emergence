from evaluate import *
def check(q,par):
    r=np.load(f'states_1_{V.tags[q]}_1.0_0.0625.npz')
    a=r['0.0'];c=coord(np.load('states_1_weak_1.0_0.0625.npz')['0.0'])
    baseline=readings(q,c,a,a,par)[0]
    def age(s):
        u=readings(q,c,a,r[str(s)],par)[0]
        return np.stack([(CubicSpline(v,T)(x[2096:2177])-T[2096:2177]).mean()for x,v in zip(u.T,baseline.T)])*1.e6
    p,m=age(1.),age(-1.)
    print(q,'nonlinear odd',(p-m)*.5,'even',(p+m)*.5)
if __name__=='__main__':
    pars=np.load('parameters.npz')
    for q in 'lmp':check(q,pars[q])
