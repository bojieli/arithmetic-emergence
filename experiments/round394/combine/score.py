from pathlib import Path
import math,numpy as np
files=sorted(Path('.').glob('pair*.log'))
assert len(files)==45
z=np.vstack([np.loadtxt(f) for f in files])
assert z.shape==(720,13) and np.isfinite(z).all()
print('cases',len(z),'unique shared-factor pairs',len(set((a,b) for a,b in z[:,:2].astype(int) if math.gcd(a,b)>1)))
for dt in [.125,.0625]:
 x=z[z[:,3]==dt]
 a,b=x[:,:2].astype(int).T
 m=np.lcm(a,b)
 print('step',dt,'single pair joint sum interaction noisy product shuffledNonconstant shuffledCorrect',sum(a==x[:,5]),sum(b==x[:,6]),*(x[:,7:11]==m[:,None]).sum(0),sum(a*b==x[:,7]),sum(x[:,11]!=1),sum(x[:,11]==m))
 for A in [.15,.5]:
    for t in [1,4,8,16]:
        sel=(x[:,2]==A)&(x[:,4]==t)
        w=x[sel]
        print(A,t,'noisy',sum(w[:,10]==m[sel]),'relative interaction rms median',np.median(w[:,12]))
