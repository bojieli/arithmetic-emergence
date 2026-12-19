import numpy as np,csv
from scipy.spatial.distance import pdist,squareform
from scipy.sparse.csgraph import minimum_spanning_tree
from scipy.sparse import csr_matrix
def tree(X):
    D=squareform(pdist(X))
    T=minimum_spanning_tree(csr_matrix(D))
    i,j=T.nonzero()
    return i,j
def score(i,j,perm):
    n=len(perm)
    assert len(i)==n-1
    branched=max(np.bincount(np.r_[i,j]))>2
    right=np.count_nonzero(abs(perm[i]-perm[j])==1)
    return ['invalid' if branched else 'correct' if right==n-1 else 'wrong',right/(n-1)]
def rowkind(kind,dt):
    y=np.load(f'{kind}_{dt}.npy',mmap_mode='r')
    rh=np.load(f'rev_{kind}_{dt}.npz')
    for n in [5,9,17,33]:
        t=np.linspace(0,80,n).astype(int)
        z=rh['start'][t]
        b=rh['back'][80-t]
        assert np.max(abs(b-z))<1e-10
        def edges(v):
            i,j=tree(v)
            return {tuple(sorted((l,k))) for l,k in zip(i,j)}
        assert edges(z)==edges(b)=={(i,i+1) for i in range(n-1)}
    rng=np.random.default_rng(5381)
    for n in [5,9,17,33]:
        for mult in [1,10,40]:
            for trial in range(100):
                ts=np.r_[0,np.cumsum(rng.integers(1,4,n-1))]*mult
                ts+=rng.integers(0,len(y)-ts[-1])
                perm=rng.permutation(n)
                a=y[ts[perm]]
                rngids=rng.choice(625,25,replace=False)
                noise=rng.normal(0,1.e-5,size=a.shape)
                for signal,sigma in [(a,0),(a+noise,1.e-5)]:
                    for col in ['625','x5','rnd25','rnd5','rnd1']:
                        X=signal if col=='625' else signal[:,::125] if col=='x5' else signal[:,rngids[:int(col[3:])]]
                        status,adj=score(*tree(X),perm)
                        rows.append([kind,dt,n,mult,trial,sigma,col,status,adj,ts[0],ts[-1]])
if __name__=='__main__':
 rows=[]
 for kind in ['mixed','wave']:
    for dt in [.0125,.00625]:
        rowkind(kind,dt)
 with open('long.csv','w') as f:
    w=csv.writer(f);w.writerow('kind dt n mult trial noise col status adj start end'.split());w.writerows(rows)
