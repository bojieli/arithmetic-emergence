from generate import *
from decode import infer
# Exact finite-difference equation on shuffled patches with known target.
for s in range(4):
 for i in [0,8,16,24,32,40]:
    f=Path(f'raw/{s}_{i}.npz')
    x=np.load(f)
    obs=x['x'][:,1:4];u=obs[:,1,1]
    l=obs[:,1,0];r=obs[:,1,2]
    off=int(np.random.default_rng(1094000+i).integers(125))
    rng=np.random.default_rng(1094000+i);rng.integers(125);p=rng.permutation(125)
    v=(r-u)*a[i,off,p]+(l-u)*a[i,(off-1)%125,p]
    b=u if s==2 else u+u*u/2
    pred=v/.02**2+(b[:,x['target']].sum(2)-4*b)/8*(1 if s==2 else 1+u)
    acc=(obs[:,2,1]+obs[:,0,1]-2*u)/.01**2
    assert abs(pred-acc).max()<1e-10
    first=infer(obs,.01)
    last=infer(obs[:,::-1],.01)
    print(s,i,abs(pred-acc).max(),abs(first[3]-last[3]).max())
    assert np.array_equal(np.sort(first[2]),np.sort(last[2]))
