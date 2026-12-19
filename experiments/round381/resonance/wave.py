from scan import *
from scipy.linalg import circulant
N=40
def run(a,dt):
    cases=[(s,r,j) for s in [0.,-.1] for r in [1,2] for j in range(4)]
    # sites h = j w + r z N/5 reduce the longitudinal and counter coordinates
    h=np.arange(N)
    init=[];vel=[];M=[];G=[];bases=[]
    for s,r,j in cases:
        k=2*np.pi*j/N
        w,z,ov,c=par(r,k,s)
        v=calc(r,k)[2][:,0]
        X=v[:,None]*np.exp(2j*np.pi*h/N)
        init.append(s+2*a*X.real)
        vel.append(2*a*w*X.imag)
        # Separate row terms for w and y, x nearest neighbors explicit.
        def row(step):
            b=np.zeros(N);b[0]=2
            for L,e in zip(J,W):
                b[L*step%N]-=e;b[-L*step%N]-=e
            return circulant(b)/8
        M.append([row(j)+row(r*x*8) for x in range(5)])
        q=circulant(2*(h==0).astype(float)-(h==(5*j)%N)-(h==(-5*j)%N))
        G.append((q/25+q@q/300)[None,:,:])
        bases.append(calc(2*r,2*k)[2])
    q,p,M,G,bases=map(np.array,[init,vel,M,G,bases])
    def force(q):
        f=q+q*q/2
        y=(M@f[...,None])[...,0]+(2*f-np.roll(f,1,axis=1)-np.roll(f,-1,axis=1))/8
        return -(1+q)*y-(G@q[...,None])[...,0]
    D=np.exp(-4j*np.pi*h/N)/N
    records=[]
    for n in range(round(160/dt)+1):
        if n>=round(80/dt) and n%round(1/dt)==0:
            records.append([np.einsum('nij,ni->nj',bases,b@D) for b in [q,p]])
        b1=force(q)
        b2=force(q+dt*p/2)
        b3=force(q+dt*p/2+dt**2*b1/4)
        b4=force(q+dt*p+dt**2*b2/2)
        q,p=q+dt*p+dt**2*(b1+b2+b3)/6,p+dt*(b1+2*b2+2*b3+b4)/6
    records=np.array(records)
    results={}
    for i,(s,r,j) in enumerate(cases):
        k=2*np.pi*j/N
        w,z,ov,c=par(r,k,s)
        obs=np.mean(abs(records[:,0,i]*z)**2+abs(records[:,1,i])**2,axis=0)/(2*w*w*a**4)
        pred=strength(r,k,s)
        results[s,r,j]=[pred.sum(),obs.sum(),obs[3]/obs.sum(),abs(obs.sum()/pred.sum()-1)]
    print('amplitude dt',a,dt,'worst error',max(v[-1] for v in results.values()))
    if a==.00005 and dt==.04:
        for s in [0.,-.1]:
            for j in range(4):
                u,v=results[s,1,j],results[s,2,j]
                print('s k predRatio measuredRatio fractionBand4 relative errors',s,2*np.pi*j/N,v[0]/u[0],v[1]/u[1],v[2],u[-1],v[-1])
for a in [.0001,.00005]:
    for dt in [.1,.04]:run(a,dt)
