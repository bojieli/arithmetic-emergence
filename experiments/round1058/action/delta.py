from edges import *
from scipy.integrate import cumulative_trapezoid as cum
from bound import upper
def compare(q,n=1006):
    r,_=state(998,q,'rest')
    out=[]
    for law in ['plus','minus']:
        x0,_=state(998,q,law)
        x1,_=state(n,q,law)
        d=m=wave(n,law)-wave(998,law)
        u=savgol_filter(x0,45,4)
        field=interp(d[:,:11],u*c)
        out.append(1e6*integ(field,initial=0)[880:].mean())
    D,_=estimate(n,q);D-=estimate(998,q)[0]
    delta=pair(np.array(out))
    print(n,q,'delta b at fixed paths',delta,'ratios (H,P)',D[:,2:4]/np.where(abs(delta[:,None])>100,delta[:,None],np.nan))
    p=np.array([edge(q,998,t)[3] for t in [238,446,655]])
    b=estimate(998,q)[0]
    a=profile(960)[3][880:].mean()*64
    _,_,A,B,K,*_=extract(q,960,dt=None)
    offset=(A-B-K)*64
    print(q,'finite uniform residual',offset,'actual R998 H,P',b[1,4:],'net residual',b[1,4:]-offset,'p scaled',p.mean(),'k estimated with offset', (b[1,2:4]-offset-D[1,2:4]/delta[1]*b[1,0])/b[1,1])
for q,n in [('l',1006),('p',1006),('p',1018),('m',1056)]:
    try:compare(q,n)
    except FileNotFoundError: print(q,n,'pending')
