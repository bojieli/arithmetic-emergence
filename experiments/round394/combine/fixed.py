from pathlib import Path
s=Path('dynamic.py').read_text()
s=s[:s.index('n=int')]+'''a=int(sys.argv[1]);b0=int(sys.argv[2])
n=int(sys.argv[3])
'''+s[s.index('d=np.array'):s.index('r=np.array')]+'''
rng=np.random.default_rng(a*100+b0)
def mode(m):return np.cos(2*np.pi*z/m+rng.uniform(0,6.28))
u,v=mode(a),mode(b0)
q0=np.array([amp*q for amp in [.15,.5] for q in (u,v,u+v)])
'''+s[s.index('# M in'):s.index('a=-force')]
exec(s)
def clean(y):
 var=y.var()
 if var<1e-24:return 0
 for j in range(1,181):
    if np.mean((y[j:]-y[:-j])**2)<1e-12*var:return j
 return 0
def fit(y):
 costs=[]
 k=np.arange(len(y))
 for j in range(1,181):
    ids=k%j
    means=np.bincount(ids,y)/np.bincount(ids)
    costs.append(len(y)*np.log(np.mean((y-means[ids])**2))+j*np.log(len(y)))
 return 1+np.argmin(costs)
for dt in [.125,.0625]:
 q=q0.copy();p=np.zeros_like(q);f=force(q)
 for it in range(1,round(16/dt)+1):
    p-=dt*.5*f;q+=dt*p;f=force(q);p-=dt*.5*f
    t=int(it*dt)
    if it*dt not in (1,4,8,16):continue
    for j,amp in enumerate([.15,.5]):
        y=q[3*j:3*j+3].mean(2)
        rng=np.random.default_rng(a*1000000+b0*1000+j*100+t)
        offset=rng.integers(n)
        U,V,W=[np.resize(np.roll(w,offset),601) for w in y]
        noisy=W+rng.normal(size=len(W))*W.std()*.25
        print(a,b0,amp,dt,t,clean(U),clean(V),clean(W),clean(U+V),clean(W-U-V),fit(noisy),fit(rng.permutation(noisy)),(W-U-V).std()/W.std(),flush=True)
