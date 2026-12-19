from measure import *
def data(q,s):
    return np.load(f'delayed_{s}_{V.tags[q] if q in V.tags else q}_1.0_0.04.npz')
def run_delay(s):
    n=2184;t=np.arange(n+1);idx=t[-89:-8]
    onset=155+552*(3-s)
    H,F=primitive(t-552*(3-s),s)
    b=(data('empty',s) if s<3 else load('empty',3,1.))['1.0']
    print('s',s,'onset',onset,'peak error RMS integral',np.max(abs(b-E*F)),np.mean((b-E*F)**2)**.5,np.trapezoid(b,t))
    c=coord(load('l',3,1.)['0.0'])
    for q in 'lmp':
        z=load(q,3,1.)
        a=z['0.0']
        d=data(q,s)
        main=d if s<3 else z
        cal={q:(phase(a,'project'),np.column_stack([c,V.features(a)[:,1:]]))}
        f=make_interp_spline(t,a,k=7)
        def emit0(z):return np.column_stack([V.phase(z),emit(z,q,cal,coeff)])
        base=emit0(a)
        def age(z):
            p=emit0(z)
            return 1e6*(np.stack([CubicSpline(v,t)(u) for u,v in zip(p.T,base.T)],1)-t[:,None])
        def pair(x,y):
            a0=age(x);a1=age(y)
            return np.stack([(a0-a1)*.5,(a0+a1)*.5])
        def block(e,warp):
            cases=main if e==1. else d
            v=[f(t+sign*e*E*H) if warp else cases[str(e*sign)] for sign in [1,-1]]
            return pair(*v)
        def mean(x):return np.mean(x[:,idx],1)
        def eval_all():
            physical=block(1.,False);half=block(.5,False)
            warp=block(1.,True);warp_half=block(.5,True)
            print('pre max through onset−80',np.max(abs(physical[:,:onset-80])))
            print('means',mean(physical).round(4),'warp',mean(warp).round(4))
            scales=np.array([2.,4.])[:,None]
            print('full−scaled half', (mean(physical)-mean(half)*scales).round(4),'warp', (mean(warp)-mean(warp_half)*scales).round(4))
            print('window slopes',np.einsum('i,jik->jk',idx-idx.mean(),physical[:,idx])/np.sum((idx-idx.mean())**2))
        print('species',q,'deployed')
        eval_all()
        old=integrate.interp
        try:
            integrate.interp=smooth
            print('symmetric');eval_all()
        finally:integrate.interp=old
if __name__=='__main__':
    for s in [1,2,3]:
        if Path(f'delayed_{s}_pure_1.0_0.04.npz').exists() and (s==3 or Path(f'delayed_{s}_empty_1.0_0.04.npz').exists()):run_delay(s)
