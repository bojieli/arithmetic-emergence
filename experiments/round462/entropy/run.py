import numpy as np, subprocess, csv, sys
case=sys.argv[1] if len(sys.argv)>1 else "base"
assert case in ["base","flat","isotropic","backward","linear"]
from pathlib import Path
z=np.arange(5); U=np.roll(np.eye(5),1,axis=1); N=128
M=(np.diag(4-2*np.cos(4*np.pi*z/5))-U-U.T)/8
phi=np.linalg.eigh(M)[1][:,0]
c=2*np.pi*(z[:,None]-z[None,:])/5
def proj(k):return np.cos(k*c)*(.4 if k else .2)
def init(seed):
    rng=np.random.default_rng(seed)
    pos=np.arange(N)
    f=2*np.pi*np.arange(1,7)[:,None]*pos/N
    wave=(rng.normal(size=(2,6))@np.cos(f)+rng.normal(size=(2,6))@np.sin(f))/np.sqrt(6)
    p=(wave.T@np.array([np.cos(4*np.pi*z/5),np.sin(4*np.pi*z/5)]))[:,None,:]*phi[None,:,None]*np.sqrt(5)
    if case in ("flat","linear"):p/=np.sqrt((p*p).mean(axis=(1,2),keepdims=True))
    noise=rng.normal(size=p.shape)
    p=noise if case=="isotropic" else p+.01*noise
    if case=="backward":p=-p
    p-=p.mean()
    return p*np.sqrt(.002/np.mean(p*p))
def pot(x):
    b=x*x
    return ((b-np.roll(b,1,2))**2+(b-b[:,:,(z[:,None]),(z[None,:]+z[:,None])%5])**2).mean((2,3))/64
def dot(x,y):return (x*y).sum((1,2,3))
def stats(x,p,rev):
    v=pot(x)
    if rev:v=.5*(v+pot(x-2*(x@proj(1))))
    kin=(p*p).mean((2,3))/2
    dx=np.roll(x,-1,axis=1)-x
    def sq(a):return (a*a).mean((2,3))
    grad=(.5*(sq(dx)+np.roll(sq(dx),1,1))+sq(dx-np.roll(dx,1,1))/12)/8
    harmonic=[]
    for k in range(3):
        u=(x-1)@proj(k)
        dv=np.roll(u,-1,1)-u
        hg=(sq(dv)+sq(dv-np.roll(dv,1,1))/12)/8
        hu=(sq(u-np.roll(u,1,2))+sq(u-u[:,:,z[:,None],(z[None,:]+z[:,None])%5]))/16
        harmonic.append(.5*sq(p@proj(k))+hg+hu)
    e=sum(harmonic) if case=="linear" else kin+v+grad
    w=e/e.sum(axis=1)[:,None]
    out=dict(energy=e.mean(1),minimum=e.min(1),peak=N*w.max(1),ipr=N*(w*w).sum(1),spatial=-(w*np.log(N*w)).sum(1),pin=x.mean((1,2,3))-1)
    for k in range(3):out["harmonic"+str(k)]=harmonic[k].mean(1)
    g=[p@proj(k) for k in range(3)]
    dims=np.array([5*N-1,10*N,10*N])
    dims=np.tile(dims,(len(p),1))
    for k in (1,2):
        d=x@(.2*k*np.sin(k*c)).T
        den=dot(d,d)
        mask=den>1e-20
        dims[mask,k]-=1
        q=dot(d,p)
        out[f'Q{k}']=q*2/25
        g[k]-=d*np.divide(q,den,where=mask,out=np.zeros_like(q))[:,None,None,None]
    r=np.stack([dot(a,a) for a in g],axis=1)
    r/=r.sum(axis=1,keepdims=True)
    for j in range(3):out['r%d'%j]=r[:,j]
    for key,groups in [('S',[[0],[1],[2]]),('S2',[[0,1],[2]]),('S1',[[0,2],[1]])]:
        a=np.stack([dims[:,group].sum(1)/2-1 for group in groups],1)
        f=np.stack([r[:,group].sum(1) for group in groups],1)
        mode=a/a.sum(1)[:,None]
        out[key]=(a*np.log(f/mode)).sum(1)/dims.sum(1)
    return out
rows=[]; traces=[]
for dt in [.1,.05]:
    for seed in range(1,9):
        for rule in (('linear',) if case=='linear' else ('orig','rev')):
            rev=rule=='rev'
            y=np.frombuffer(subprocess.check_output(['./evolve',str(dt),str(2 if rule=="linear" else int(rev))],input=init(seed).tobytes()),float).reshape(84,2,N,5,5)
            a=stats(y[:,0],y[:,1],rev)
            meta=dict(dt=dt,seed=seed,rule=rule)
            for i,t in enumerate([*range(0,401,5),'reverse','changed','changed_reverse']):traces.append(dict(**meta,t=t,**{k:v[i] for k,v in a.items()}))
            def err(i):
                return np.sqrt(np.mean((y[i,0]-1)**2+(y[i,1]+y[0,1])**2)/.002)
            for k in ['energy','peak','ipr','spatial','Q1','Q2','S','S1','S2']:
                assert abs(a[k][80]-(-1 if k.startswith('Q') else 1)*a[k][82])<1e-10,k
            d=dict(**meta,energy_err=np.max(abs(a['energy']/.001-1)),charge_err=np.max(abs(a['Q1']+a['Q2'])),pin_err=max(abs(a['pin'])),echo=err(81),hidden=err(83),hiddenS=a['S'][83]-a['S'][0],echoS=a['S'][81]-a['S'][0])
            for k in ['S','S2','S1','peak','ipr','spatial']:
                d[k+'0']=a[k][0]
                d[k+'late']=a[k][60:81].mean()
                d[k+'diff']=d[k+'late']-d[k+'0']
            d['both']=int(np.sum((a['S'][60:81]>a['S'][0])&(a['ipr'][60:81]>a['ipr'][0])))
            rows.append(d)
            print(seed,rule,dt,d['echo'],d['hidden'],d['energy_err'],flush=True)
for path,data in [('scores.csv',rows),('traces.csv',traces)]:
    with open(path if case=='base' else case+'_'+path,'w') as f:
        w=csv.DictWriter(f,fieldnames=data[0]); w.writeheader();w.writerows(data)
