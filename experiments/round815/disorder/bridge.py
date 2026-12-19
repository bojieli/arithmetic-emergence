from ensemble import *
from scipy.linalg import eigvalsh
def bridge(L,rng):
    # Condition on return at step L to make every seam primitive
    start=rng.integers(N)
    q=start
    freq=[np.eye(N)[start]]
    for _ in range(L):freq.append((freq[-1]@P))
    path=[]
    for j in range(L):
        path.append(q)
        trial=idx[:,q]
        w=freq[L-j-1][trial]
        q=trial[rng.choice(4,p=w/w.sum())]
    assert q==start
    return np.array(path)
def calc(b,h):
    gap=b.min()*4*(np.sin(np.pi/len(b))/h)**2
    if gap<=mu:
        D=np.roll(np.eye(len(b)),-1,0)-np.eye(len(b))
        gap=min(eigvalsh(D.T@(v[:,None]*D),subset_by_index=(1,1))[0] for v in b.T)/h**2
    assert gap>mu
    K=operator(b,h,mu,V)
    s0=np.sqrt(operator(b,h,0,U[:,:1])[0,0])
    return [*project(K,s0),gap]
if __name__=='__main__':
    np.set_printoptions(precision=7,suppress=True,linewidth=200)
    rng=np.random.default_rng(81502)
    for L in [125,250]:
        tab=table(769 if L==125 else 770)[1]
        paths=np.array([bridge(L,rng)for _ in range(32)])
        np.savetxt(f'bridges{L}.txt',paths,fmt='%d')
        for h in ([.02,.04] if L==125 else [.02]):
            print('L h control',L,h,np.array(calc(tab,h)))
            rows=np.array([calc(T[path],h)for path in paths])
            np.savetxt(f'finite{L}_{h}.txt',rows,fmt='%.10g')
            print('bridge',L,h,'min gap',rows[:,9].min())
            summary(rows[:,:9])
            z=np.array([fast(1/(1/T[path]).mean(0))[:9] for path in paths])
            print('mean shift vs limit',np.mean(rows[:,:9]-z,axis=0),flush=True)
