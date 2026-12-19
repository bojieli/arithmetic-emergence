from pathlib import Path
s=Path('dynamic.py').read_text()
s=s.replace('n=int(sys.argv[1])','m=int(sys.argv[1]);n=2*m').replace('i for i in range(1,n//2+1) if math.gcd(i,n)==1','2*i for i in range(1,m//2+1) if math.gcd(i,m)==1').replace('[.125,.0625]','[.03125,.015625]')
s=s[:s.index('    for j,u in enumerate(obs)')]+'''
    def detect(v,eps):
        den=np.var(v)
        if den<1e-16:return 0
        for lag in range(1,65):
            if np.mean((v[lag:]-v[:-lag])**2)<eps*den:return lag
        return 0
    for j,u in enumerate(obs):
        v=y[j]
        rr=np.random.default_rng(1000000*m+1000*j+int(it*dt))
        trace=np.resize(np.roll(v,rr.integers(n)),251)
        noisy=trace+rr.normal(size=len(trace))*.25*trace.std()
        print(m,r[j]//2,A[j],dt,it*dt,u==r[j],detect(trace,1.e-12),detect(noisy,.25),detect(rr.permutation(noisy),.25),abs(v[:m]-v[m:]).max(),flush=True)
'''
exec(s)
