from pathlib import Path
import numpy as np
from itertools import combinations
rows=[]
for n in [60,72,84,120]:
 for a,b in combinations([i for i in range(4,31) if n%i==0],2):
    x=np.loadtxt(f'fixed{n}_{a}_{b}.log')
    assert x.shape==(16,13) and (x[:,0]==a).all() and (x[:,1]==b).all() and np.isfinite(x).all()
    rows.append(np.column_stack((x,np.full(16,n))))
z=np.vstack(rows)
print('unique pairs',len(set(map(tuple,z[:,:2]))))
for dt in [.125,.0625]:
 x=z[z[:,3]==dt]
 a,b=x[:,:2].astype(int).T
 m=np.lcm(a,b)
 for n in [60,72,84,120,0]:
    use=(x[:,-1]==n) if n else (m<x[:,-1])
    w=x[use]
    print(dt,n,len(w),'joint sum residual noisy product n shuffledCorrect',*(w[:,7:11]==m[use,None]).sum(0),sum(a[use]*b[use]==w[:,7]),sum(w[:,-1]==w[:,7]),sum(w[:,11]==m[use]))
