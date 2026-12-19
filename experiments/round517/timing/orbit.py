from score import *
from functools import lru_cache
charge=dict(a=1.45258993,b=.90859257,c=1.67453551,d=1.62926401)
@lru_cache(None)
def pred(p,D,t0,kind):
    t=np.arange(1101,dtype=float)
    qr,qs=map(charge.get,p)
    mass=qr+qs
    if kind=='newton':
        # t = sqrt(D³/2m) (angle + sin(angle)cos(angle)), r=D cos²(angle)
        def distances(t):
            a=t*np.sqrt(2*mass/D**3)
            b=a/2
            for _ in range(8):b-=(b+np.sin(b)*np.cos(b)-a)/(2*np.cos(b)**2)
            return D*np.cos(b)**2,np.sqrt(2*mass/D)*np.tan(b)
        r,w=distances(t)
        x=qs/mass*(D-r)
        v=qs/mass*w
        R=r.copy()
        for _ in range(15):
            rs,ws=distances(t-R)
            R=D-qr/mass*(D-rs)-x
        u=qr/mass*ws
        assert min((t-R)[t>=t0])>0
        G=-qs/R*np.sqrt((1+u)/(1-u))
        K=(1+G)*(np.sqrt(1-v*v)-1)
    else:
        G=-qs/D-qs*mass*t*t/(2*D**4)
        if kind=='delay':G+=qs*qr/(2*D**2)
        K=-.5*(qs*t/D**2)**2
    m=(t>=t0)&(t<=dict(zip([450,700,900],[600,900,1100]))[t0])
    def rate(x):
        f=np.cumsum(x)-.5*x
        return np.polyfit(t[m],f[m],1)[0]*1e6
    return rate(G),rate(K)
def replace(rows,D,k):
    return {(p,j,t):np.array([*pred(p,D,t,k),v[2]]) for (p,j,t),v in rows.items()}
for k in ['early','delay','newton']:
    for dt in [.1,.05,'rich']:
        ts=[replace(get([496,502],220,dt),220,k),replace(get([504],220,dt,phase='other'),220,k),replace(get([496,502],260,dt),260,k)]
        for D in [260,300]:
            full=replace(get([509],D,dt,phase='all'),D,k)
            ts.extend([full,averaged(full)])
        print(k,dt,'train phase aligned260 all260 avg260 all300 avg300')
        for model in models:
            A,y=design(ts[0],model)
            c=np.linalg.lstsq(A,y,rcond=None)[0]
            err=[rms(z-X@c) for X,z in (design(t,model) for t in ts)]
            print(model,' '.join('%.2f'%v for v in err),'coeff',np.round(c,5))
