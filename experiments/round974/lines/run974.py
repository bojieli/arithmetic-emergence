import sys
sys.path.insert(0,'../../round962/rotor')
from same import *
sys.path.insert(0,'../../round889/plane')
from score import score,tensor
def draw974(n,seed,mode=0):
    rng=np.random.default_rng([974,n,seed])
    # phase empirical stationary approximation from extended clean orbit with 2^12 macro digits
    starts=rng.integers(2000,len(v)-n-500,size=2*n)
    group=rng.integers(N,size=2*n)
    direct=rng.integers(2,size=2*n)
    if mode==1:
        direct[:]=0
    if mode==2:
        group[:]=0
    q=np.arange(n)[None,:]
    x=starts[:,None]+np.where(direct[:,None]==0,q,(n-1)-q)
    r=moves[v[x],group[:,None]]
    a=np.stack([r[:n],r[n:].T])
    for i,row in enumerate(a):
        check=(idx[:,row]==np.roll(row,-1,axis=1-i)).any(axis=0)
        assert np.all(np.moveaxis(check,1-i,-1)[...,:-1])
    return a
def orbit(n):
    count=np.zeros(N,int)
    v=np.zeros(n,np.uint8)
    p=0
    for j in range(n):
        v[j]=p
        p0=p
        p=links[p,2*pop(count[p])]
        count[p0]+=1
    return v
if __name__=='__main__':
    v=orbit(500*2**12)
    np.set_printoptions(precision=9,linewidth=230)
    print('mode n trialcount c K line parallel transverse maxBranch W meanGap medianLabelGap scaledCorrector maxKerr flux rmsDiv',flush=True)
    for mode, sizes in [(0,[(16,24),(32,16),(64,8),(128,4)]),(1,[(32,8),(64,4)]),(2,[(32,8),(64,4)])]:
        for n,m in sizes:
            results=[]
            for seed in range(m):
                results.append(score(tensor(draw974(n,seed,mode)),n))
            y=np.array(results)
            np.savetxt(f'scores{mode}_{n}.txt',y)
            print(mode,n,m,'mean',y.mean(0),flush=True)
            print('SE',y.std(0,ddof=1)/np.sqrt(m),flush=True)
