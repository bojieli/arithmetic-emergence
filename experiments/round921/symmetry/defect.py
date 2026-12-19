from patch import *
# Independent replacement by random offset at each bond
def base(n):
    x=np.arange(n)
    f=np.minimum(x,n-x);g=np.maximum(f,np.roll(f,1))
    pos=np.indices((n,n,n))[::-1]
    return np.array([q[(f[pos[i]]+sum(g[pos[j]]for j in range(3)if j!=i))%250]for i in range(3)])
a=T.mean();h=1/np.mean(1/T)
for p in [.0001,.001,.01,.05]:
    up=np.sqrt(1+p*(a/T.min()-1))-1
    down=1-np.sqrt(1/(1+p*(T.max()/h-1)))
    print('p',p,'speed drift bounds',down,up)
for n,m in [(16,48),(32,16)]:
    s=base(n)
    vals=np.array([np.trace(solve(s,g))/3 for g in [0,34,84]])
    rng=np.random.default_rng([921,10,n])
    for p in [.001,.01,.05]:
        d=[]
        for j in range(m):
            y=np.where(rng.random(s.shape)<p,rng.integers(N,size=s.shape),s)
            k=np.stack([solve(y,g)for g in [0,34,84]])
            v=np.linalg.eigvalsh(k)
            d.append(np.column_stack([np.sqrt(v.mean(1)/vals)-1,np.ptp(np.sqrt(v),axis=1)/np.sqrt(vals)]))
        y=np.array(d)
        print(n,p,m,'relative speed change, SE and principal span',np.column_stack((y[:,:,0].mean(0),y[:,:,0].std(0,ddof=1)/np.sqrt(m),y[:,:,1].mean(0))),flush=True)
